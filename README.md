# Kitchen Book

Kendra's personal recipe app. A static web app served by GitHub Pages and installed to the iPhone home screen.

## Files
- `index.html`: the whole app (UI, search, filters, avoid list, nutrition, cook mode)
- `recipes.json`: every recipe. The app fetches this on open, so editing it updates the app.
- `photos/`: recipe photos, referenced by a recipe's `photo` field (file name only)
- `sw.js`: offline cache (network first, so updates show up straight away)
- `tools/build_recipes.py`: per-100 g nutrient table (USDA reference values) and the script that built the starter recipes and their per-serving nutrition

## Recipe format
```json
{
  "id": "kebab-case-id",
  "title": "Dish name",
  "cat": "entrees | lunches | soups | appetizers | sides | desserts | drinks | appendix",
  "serves": 2, "yu": "servings",          // yu: "tsp", "muffins", etc. Optional "default": starting count
  "url": "https://... (optional, web source)",
  "active": 15, "total": 35,               // minutes
  "icon": "skillet | pot | wrap | olive | leaf | pear | jar | lemon | fish | bowl | muffin | donut | bars | glass",
  "src": "Claude", "The Encyclopedia of Mediterranean" or a site name, "page": 123,
  "med": true, "tags": [],                 // tags: "salad", "meatsub"
  "ing": [ // q null = no amount shown (e.g. frying oil)
    {"n": "name, prep", "q": 0.75, "u": "lb|oz|cup|tbsp|tsp|can (15 oz)|", "g": 340, "f": ["poultry"]}],
  "steps": [{"t": "Step title", "x": "Text with {0} ingredient placeholders", "s": 600}],
  "notes": "", "photo": null,
  "nut": { per-serving values: kcal prot fat sfa mufa pufa n3 n6 chol carb fib sug na k ca fe mg p zn vA vC vD vE vK b1 b2 b3 b6 fol b12 }
}
```
Ingredient flags (`f`): meat, poultry, fish, shellfish, egg, dairy, gluten, grain, legume, sugar, honey, nut, sesame, fodmap, liq. Diet tags are computed from these flags plus `nut`.

Style rule: plain ingredients and steps. No commentary.

## Versions (vegetarian / vegan)
A recipe can carry `"vars": [{"k":"vegetarian","label":"Vegetarian","title":"(optional new name)","ing":[...],"steps":[...],"nut":{...}}]`.
Each version holds its own full ingredient list, steps and per-serving nutrition. The app shows Original / version buttons on the recipe,
and filters, search and the avoid list fall back to a version when the original doesn't qualify.
In `tools/build_recipes.py`, versions are written in `VARS` as replacements by ingredient index (None removes one) and step overrides
by step index (None removes one); placeholders are renumbered automatically.

## Cuisines
Recipes carry `"cz": ["greek"]` (a sub-cuisine code) or a region code (`"middle-eastern"`). The region/sub list is `CUISINES` in index.html;
codes are set per recipe in the `CZ` map in `tools/build_recipes.py`. Filtering by a region includes all its sub-cuisines.

## Nutrition log

- The Nutrition tab logs food by day and week. Entries live in localStorage (`kb-settings` → `nlog`, goals in `ngoal`); the Export log button saves a JSON backup and Import log merges one back.
- "I ate this" on a recipe logs per-serving numbers. Marking a meal cooked (plan check mark or cook mode Finish) logs 1 serving automatically, with Undo.
- Quick add searches `foods.json`, which `tools/build_recipes.py` writes from the same per-100 g table the recipes use (household units come from the recipe ingredient amounts).
- Photo logging calls the Claude API straight from the phone with a key typed into Nutrition > Goals and setup. The key is stored only in localStorage (`kb-key`), never in the repo. A photo costs well under a cent.

## Prices, meal plan, groceries
- `tools/prices.py` holds store-brand package prices per ingredient key (`k`). The build writes `prices.json`; cost per serving counts only the grams each recipe uses (optional ingredients and water excluded). Price edits made in the app are stored on the device.
- Meal plan entries, the grocery list and the pantry live in localStorage (`kb-settings` → `plan`, `groc`, `pantry`). Pantry items are hidden from the grocery list; marking one as run out adds it back. Adding a recipe to the plan copies its scaled ingredients to the list; checking an item removes it (with Undo).

## Weekly dinner suggestions
`.github/workflows/weekly-dinners.yml` runs every Sunday (and on demand from the Actions tab). It runs `tools/weekly_dinners.py`, which asks Claude for 3 dinners, saves them to `tools/weekly.json`, rebuilds the recipe data and commits. The app shows them as Yes/No cards in the Meal plan tab. Needs the repository secret `ANTHROPIC_API_KEY`. Preferences and avoid rules are at the top of `tools/weekly_dinners.py`.
