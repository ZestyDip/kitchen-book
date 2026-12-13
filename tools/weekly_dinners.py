#!/usr/bin/env python3
"""Ask Claude for this week's 3 dinner suggestions and save them to tools/weekly.json.

Run by .github/workflows/weekly-dinners.yml every Sunday. Needs the ANTHROPIC_API_KEY secret.
The build (tools/build_recipes.py) turns weekly.json into hidden "suggested" recipes;
the app shows them as yes/no cards in the Meal plan tab.

Test without a key:  MOCK_RESPONSE=path/to/reply.json python3 tools/weekly_dinners.py
Run again for a week that already has suggestions:  FORCE=1 python3 tools/weekly_dinners.py
"""
import json, os, re, subprocess, sys, urllib.request, urllib.error, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
WEEKLY = os.path.join(HERE, "weekly.json")
MODEL = "claude-sonnet-5-5"          # change here to use another Claude model
KEEP_WEEKS = 6

# ---- Edit these to change what gets suggested -------------------------------------------
PREFERENCES = """\
- 3 dinners, each for exactly 2 servings. She cooks one on Monday, one on Wednesday and one on
  Friday, and eats the second serving as leftovers the next day, so every dish must reheat well.
- Healthy, whole-food cooking: roughly 350 to 700 calories per serving, plenty of vegetables, lean
  protein, whole grains or potatoes. Baked, roasted, simmered, steamed, boiled or lightly sauteed.
- Different from each other: three different main proteins or bases (for example one poultry, one
  fish or seafood, one vegetarian), and three different cuisines or regions across the week.
- Everyday ingredients from a normal US grocery store. Under about 30 minutes of hands-on time.
- Plant milk instead of dairy milk. Use stock instead of wine or any other alcohol.
"""
AVOID = """\
She has a stomach condition. Never use or mention any of these:
tomato in any form (sauce, paste, salsa, ketchup), onion, shallot, lemon, lime, vinegar or any
other acidic ingredient (no pickles, no citrus juice, no wine), caffeine or coffee, chocolate or
cocoa, alcohol, and nothing fried, deep-fried, pan-fried or greasy. Do not use lemon, lime or
vinegar as a substitute for anything either.
"""
# ------------------------------------------------------------------------------------------

BANNED = re.compile(
    r"\b(tomato(es)?|marinara|ketchup|salsa|onions?|shallots?|scallions?|lemons?|limes?|vinegar|"
    r"wine|beer|brandy|whiskey|whisky|cognac|vermouth|champagne|rum|vodka|coffee|espresso|"
    r"chocolate|cocoa|cacao|deep[- ]?fr(y|ied)|pan[- ]?fr(y|ied)|fried)\b", re.I)
UNITS = {"", "tsp", "tbsp", "cup", "oz", "lb", "pinch", "g", "ml"}
ICONS = {"skillet", "pot", "fish", "bowl"}
CUISINES = {"american", "southern", "tex-mex", "cajun", "midwestern", "new-england", "southwestern",
            "californian", "hawaiian", "canadian", "greek", "italian", "spanish", "portuguese", "french",
            "german", "british", "scandinavian", "eastern-european", "turkish", "lebanese", "persian",
            "israeli", "middle-eastern", "north-african", "west-african", "ethiopian", "indian", "thai",
            "chinese", "japanese", "korean", "vietnamese", "mexican", "caribbean", "central-american",
            "brazilian", "peruvian", "argentinian", "colombian"}


def next_monday(today=None):
    if today is None:
        try:
            from zoneinfo import ZoneInfo
            today = datetime.datetime.now(ZoneInfo("America/Chicago")).date()
        except Exception:
            today = datetime.date.today()
    return today + datetime.timedelta(days=(7 - today.weekday()) % 7)


def load_weekly():
    try:
        return json.load(open(WEEKLY))
    except Exception:
        return {"weeks": []}


def save_weekly(data):
    json.dump(data, open(WEEKLY, "w"), indent=1)


def allowed_ingredients():
    recipes = json.load(open(os.path.join(ROOT, "recipes.json")))
    prices = json.load(open(os.path.join(ROOT, "prices.json")))["items"]
    suggested = {r["id"] for r in recipes if r.get("sug")}
    keys = {}
    for r in recipes:
        if r["id"] in suggested:
            continue
        for i in r["ing"]:
            k = i["k"]
            if i.get("o") or k.endswith("_home") or k not in prices:
                continue
            if BANNED.search(k.replace("_", " ")) or BANNED.search(prices[k]["n"]):
                continue
            keys[k] = prices[k]["n"]
    keys["water"] = "water"
    return keys, [r["title"] for r in recipes if r["id"] not in suggested]


def call_claude(system, user):
    mock = os.environ.get("MOCK_RESPONSE")
    if mock:
        return open(mock).read()
    key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not key:
        sys.exit("ANTHROPIC_API_KEY is not set. Add it as a repository secret in GitHub.")
    body = json.dumps({"model": MODEL, "max_tokens": 8000, "system": system,
                       "messages": [{"role": "user", "content": user}]}).encode()
    req = urllib.request.Request("https://api.anthropic.com/v1/messages", data=body, headers={
        "x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as e:
        sys.exit(f"Claude API error {e.code}: {e.read().decode()[:500]}")
    return "".join(b.get("text", "") for b in data["content"] if b.get("type") == "text")


def parse(text):
    a, b = text.find("{"), text.rfind("}")
    if a < 0 or b < a:
        raise ValueError("reply had no JSON object")
    return json.loads(text[a:b + 1])


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:48]


def validate(obj, keys, wk, taken_ids):
    """Return (recipes, problems). Fixes ids; reports anything wrong."""
    problems, out = [], []
    recs = obj.get("recipes") if isinstance(obj, dict) else None
    if not isinstance(recs, list) or len(recs) != 3:
        return [], ["The reply must contain exactly 3 recipes in a 'recipes' list."]
    suffix = wk[5:7] + wk[8:]
    for n, r in enumerate(recs, 1):
        t = str(r.get("title", "")).strip()
        if not t:
            problems.append(f"Recipe {n} has no title.")
            continue
        rid = slug(t) + "-" + suffix
        if rid in taken_ids:
            problems.append(f"Recipe {n} ({t}) duplicates an existing id; choose a different dish.")
        ings = r.get("ing") or []
        steps = r.get("steps") or []
        if not (4 <= len(ings) <= 18):
            problems.append(f"{t}: needs 4 to 18 ingredients.")
        if not (3 <= len(steps) <= 10):
            problems.append(f"{t}: needs 3 to 10 steps.")
        clean_ing = []
        for i in ings:
            k = i.get("k")
            if k not in keys:
                problems.append(f"{t}: ingredient key '{k}' is not in the allowed list.")
                continue
            try:
                q, g = float(i["q"]), float(i["g"])
            except Exception:
                problems.append(f"{t}: ingredient '{i.get('n')}' needs numeric q and g.")
                continue
            u = i.get("u", "")
            if u not in UNITS:
                problems.append(f"{t}: unit '{u}' is not allowed (use one of {sorted(UNITS)}).")
            if k != "water" and g <= 0:
                problems.append(f"{t}: ingredient '{i.get('n')}' needs grams above 0.")
            clean_ing.append(dict(n=str(i["n"]).strip(), q=q, u=u, g=g, k=k))
        clean_steps = []
        for s in steps:
            x = str(s.get("x", ""))
            for m in re.findall(r"\{(\d+)\}", x):
                if int(m) >= len(clean_ing):
                    problems.append(f"{t}: step uses {{{m}}} but there are only {len(clean_ing)} ingredients.")
            clean_steps.append(dict(t=str(s.get("t", "")).strip(), x=x, s=int(s.get("s") or 0)))
        text = " ".join([t] + [i["n"] for i in clean_ing] + [s["t"] + " " + s["x"] for s in clean_steps])
        hit = BANNED.search(text)
        if hit:
            problems.append(f"{t}: contains '{hit.group(0)}', which she must avoid.")
        cz = [c for c in (r.get("cz") or []) if c in CUISINES] or ["american"]
        icon = r.get("icon") if r.get("icon") in ICONS else "skillet"
        out.append(dict(id=rid, title=t, active=int(r.get("active") or 20), total=int(r.get("total") or 40),
                        icon=icon, cz=cz, ing=clean_ing, steps=clean_steps, notes=""))
    if len({r["title"] for r in out}) != len(out):
        problems.append("The three recipes must be different dishes.")
    return out, problems


def build_check(data):
    """Run the real build on the candidate file; return (ok, message)."""
    old = open(WEEKLY).read() if os.path.exists(WEEKLY) else None
    save_weekly(data)
    p = subprocess.run([sys.executable, os.path.join(HERE, "build_recipes.py")], cwd=ROOT,
                       capture_output=True, text=True)
    msg = ""
    ok = p.returncode == 0
    if not ok:
        msg = "The build failed: " + (p.stderr or p.stdout)[-400:]
    else:
        recipes = {r["id"]: r for r in json.load(open(os.path.join(ROOT, "recipes.json")))}
        wk = data["weeks"][-1]
        for r in wk["recipes"]:
            kcal = recipes[r["id"]]["nut"]["kcal"]
            if not 250 <= kcal <= 900:
                ok = False
                msg += f"{r['title']} works out to {kcal:.0f} calories per serving; check the gram amounts. "
    if not ok:
        if old is None:
            os.remove(WEEKLY)
        else:
            open(WEEKLY, "w").write(old)
    return ok, msg


def main():
    wk = next_monday().isoformat()
    data = load_weekly()
    if any(w["wk"] == wk for w in data["weeks"]) and not os.environ.get("FORCE"):
        print(f"Suggestions for the week of {wk} already exist. Set FORCE=1 to replace them.")
        return
    data["weeks"] = [w for w in data["weeks"] if w["wk"] != wk][-(KEEP_WEEKS - 1):]
    keys, titles = allowed_ingredients()
    recent = [r["title"] for w in data["weeks"][-3:] for r in w["recipes"]]
    taken = {r["id"] for w in data["weeks"] for r in w["recipes"]}
    system = ("You write dinner recipes for one person's recipe app. You reply with a single JSON object "
              "and nothing else.\n\n" + AVOID + "\nWhat she wants:\n" + PREFERENCES)
    schema = {"recipes": [{"title": "Dish name", "active": 25, "total": 50, "icon": "skillet | pot | fish | bowl",
                           "cz": ["american"],
                           "ing": [{"n": "boneless skinless chicken breasts", "q": 0.75, "u": "lb", "g": 340,
                                    "k": "chicken_breast"}],
                           "steps": [{"t": "Short step title", "x": "Cut {1} into cubes. Toss with {3}.",
                                      "s": 0}]}]}
    user = (f"Write 3 dinners for the week starting Monday {wk}.\n\n"
            "Rules for the JSON:\n"
            "- Each ingredient's 'k' must be one of the allowed keys below, exactly as written. Pick the closest key.\n"
            "- 'q' and 'u' are the amount for 2 servings in cooking units; 'u' is one of "
            f"{sorted(UNITS)} (use '' for counted items like '2 medium sweet potatoes'). "
            "'g' is the weight in grams of that whole amount, as accurately as you can (it drives nutrition and "
            "cost). Water gets g of 0 or its real weight.\n"
            "- Steps refer to ingredients by position with {0}, {1}, ... (the index in the 'ing' list); the app "
            "swaps in the amount and name. Put timers in 's' as seconds (0 if none).\n"
            "- 'cz' is a list of cuisine slugs, for example american, southern, new-england, italian, greek, "
            "mexican, thai.\n"
            "- Write plain ingredients and steps with no chatty commentary.\n\n"
            f"Do not repeat any of these recent suggestions: {recent or 'none yet'}.\n"
            f"Existing recipes in her app, so you do not duplicate them: {'; '.join(titles)}\n\n"
            "Allowed ingredient keys (key: name):\n" + "\n".join(f"{k}: {n}" for k, n in sorted(keys.items())) +
            "\n\nJSON shape:\n" + json.dumps(schema, indent=1))
    feedback = ""
    for attempt in range(1, 4):
        text = call_claude(system, user + feedback)
        try:
            recs, problems = validate(parse(text), keys, wk, taken)
        except Exception as e:
            recs, problems = [], [f"Could not read the reply: {e}"]
        if not problems:
            cand = dict(data)
            cand["weeks"] = data["weeks"] + [dict(wk=wk, recipes=recs)]
            ok, msg = build_check(cand)
            if ok:
                print(f"Saved 3 suggestions for the week of {wk}: " + ", ".join(r["title"] for r in recs))
                return
            problems = [msg]
        print(f"Attempt {attempt} rejected: {problems}", file=sys.stderr)
        feedback = "\n\nYour previous reply was rejected for these reasons. Fix them and reply with the full JSON again:\n- " + "\n- ".join(problems)
    sys.exit("Could not get a valid set of suggestions after 3 attempts.")


if __name__ == "__main__":
    main()
