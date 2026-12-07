import json

# per 100 g: kcal prot fat sfa mufa pufa n3 n6 chol carb fib sug na k ca fe mg p zn vA vC vD vE vK b1 b2 b3 b6 fol b12
K = "kcal prot fat sfa mufa pufa n3 n6 chol carb fib sug na k ca fe mg p zn vA vC vD vE vK b1 b2 b3 b6 fol b12".split()
T = {
 "chicken_thigh":[121,19.7,4.1,1.0,1.4,0.9,0.05,0.8,94,0,0,0,95,240,7,0.8,23,190,1.8,9,0,0.1,0.2,1.9,0.08,0.18,5.5,0.5,6,0.6],
 "chicken_breast":[120,22.5,2.6,0.6,0.7,0.4,0.03,0.35,73,0,0,0,45,334,5,0.4,28,213,0.7,9,0,0.1,0.2,0.2,0.09,0.12,9.6,0.8,4,0.2],
 "salmon":[208,20.4,13.4,3.1,3.8,3.9,2.6,0.9,55,0,0,0,59,363,9,0.3,27,240,0.4,58,0,11,3.6,0.1,0.21,0.16,8.7,0.64,26,3.2],
 "turkey":[150,18.7,8.3,2.2,3.0,2.1,0.1,1.8,74,0,0,0,69,224,19,1.0,21,193,2.5,12,0,0.3,0.1,0,0.06,0.17,5.4,0.4,7,1.2],
 "egg":[143,12.6,9.5,3.1,3.7,1.9,0.1,1.6,372,0.7,0,0.4,142,138,56,1.75,12,198,1.3,160,0,2.0,1.05,0.3,0.04,0.46,0.08,0.17,47,0.89],
 "feta":[265,14.2,21.3,14.9,4.6,0.6,0.27,0.3,89,3.9,0,4.1,1140,62,493,0.65,19,337,2.9,125,0,0.4,0.18,1.8,0.15,0.84,1.0,0.42,32,1.69],
 "greek_yogurt":[97,9.0,5.0,2.4,1.0,0.1,0.02,0.1,13,4.0,0,4.0,35,141,100,0,11,135,0.5,26,0,0,0,0,0.02,0.28,0.2,0.06,5,0.75],
 "yogurt":[61,3.5,3.3,2.1,0.9,0.1,0.03,0.07,13,4.7,0,4.7,46,155,121,0.05,12,95,0.6,27,0.5,0.1,0.06,0.2,0.03,0.14,0.08,0.03,7,0.37],
 "chickpeas":[139,7.0,2.8,0.3,0.6,1.2,0.04,1.1,0,22.5,7.6,0,240,172,43,1.3,33,110,0.9,1,0.1,0,0.3,3.5,0.03,0.02,0.15,0.6,58,0],
 "red_lentils":[358,23.9,2.2,0.38,0.38,0.9,0.1,0.8,0,63.1,10.8,1.5,7,578,48,7.4,59,294,3.6,2,1.7,0,0.5,5,0.5,0.1,1.5,0.4,204,0],
 "pumpkin":[34,1.1,0.3,0.15,0.04,0.02,0,0.02,0,8.1,2.9,3.3,5,206,26,1.4,23,35,0.17,953,4.2,0,1.06,16,0.02,0.08,0.37,0.06,12,0],
 "spinach":[23,2.9,0.4,0.06,0.01,0.17,0.14,0.03,0,3.6,2.2,0.4,79,558,99,2.7,79,49,0.5,469,28,0,2.0,483,0.08,0.19,0.72,0.2,194,0],
 "cherry_tomatoes":[18,0.9,0.2,0.03,0.03,0.08,0,0.08,0,3.9,1.2,2.6,5,237,10,0.27,11,24,0.17,42,13.7,0,0.54,7.9,0.04,0.02,0.6,0.08,15,0],
 "crushed_tomatoes":[32,1.6,0.3,0.04,0.04,0.1,0.01,0.1,0,7.3,1.9,4.4,132,293,34,1.3,20,32,0.27,23,9.2,0,1.25,2.9,0.08,0.05,1.2,0.15,13,0],
 "onion":[40,1.1,0.1,0.04,0.01,0.02,0,0.01,0,9.3,1.7,4.2,4,146,23,0.2,10,29,0.17,0,7.4,0,0.02,0.4,0.05,0.03,0.12,0.12,19,0],
 "garlic":[149,6.4,0.5,0.09,0.01,0.25,0.02,0.23,0,33,2.1,1.0,17,401,181,1.7,25,153,1.16,0,31,0,0.08,1.7,0.2,0.11,0.7,1.24,3,0],
 "lemon_juice":[22,0.35,0.24,0.04,0.01,0.02,0,0.02,0,6.9,0.3,2.5,1,103,6,0.08,6,8,0.05,1,38.7,0,0.15,0,0.02,0.02,0.09,0.05,20,0],
 "olive_oil":[884,0,100,13.8,73,10.5,0.76,9.8,0,0,0,0,2,1,1,0.56,0,0,0,0,0,0,14.4,60,0,0,0,0,0,0],
 "olives":[145,1.0,15.3,2.0,11.3,1.3,0.09,1.2,0,3.8,3.3,0.5,1556,42,52,0.5,11,4,0.04,20,0,0,3.8,1.4,0.02,0.01,0.24,0.03,3,0],
 "parsley":[36,3.0,0.8,0.13,0.29,0.12,0.01,0.11,0,6.3,3.3,0.9,56,554,138,6.2,50,58,1.07,421,133,0,0.75,1640,0.09,0.1,1.3,0.09,152,0],
 "oregano":[265,9,4.3,1.6,0.7,1.4,0.6,0.7,0,69,42.5,4.1,25,1260,1597,36.8,270,148,2.7,85,2.3,0,18.3,622,0.18,0.53,4.6,1.04,237,0],
 "cumin":[375,17.8,22.3,1.5,14,3.3,0.18,3.1,0,44.2,10.5,2.25,168,1788,931,66.4,366,499,4.8,64,7.7,0,3.3,5.4,0.63,0.33,4.6,0.44,10,0],
 "paprika":[282,14.1,12.9,2.1,1.7,7.8,0.46,7.3,0,54,34.9,10.3,68,2280,229,21.1,178,314,4.3,2463,0.9,0,29.1,80,0.33,1.23,10.1,2.1,49,0],
 "turmeric":[312,9.7,3.25,1.8,0.45,0.75,0.05,0.7,0,67,22.7,3.2,27,2080,168,55,208,299,4.5,0,0.7,0,4.4,13.4,0.06,0.15,1.35,0.11,20,0],
 "cayenne":[318,12,17.3,3.3,2.8,8.4,0.65,7.7,0,56.6,27.2,10.3,30,2014,148,7.8,152,293,2.5,2081,76.4,0,29.8,80,0.33,0.92,8.7,2.45,106,0],
 "coriander":[298,12.4,17.8,1.0,13.6,1.75,0,1.75,0,55,41.9,0,35,1267,709,16.3,330,409,4.7,0,21,0,0,0,0.24,0.29,2.1,0,0,0],
 "cinnamon":[247,4,1.2,0.35,0.25,0.07,0.01,0.04,0,80.6,53.1,2.2,10,431,1002,8.3,60,64,1.8,15,3.8,0,2.3,31.2,0.02,0.04,1.3,0.16,6,0],
 "black_pepper":[251,10.4,3.3,1.4,0.74,1.0,0.15,0.85,0,64,25.3,0.64,20,1329,443,9.7,171,158,1.2,27,0,0,1.0,164,0.11,0.18,1.1,0.29,17,0],
 "garlic_powder":[331,16.6,0.7,0.25,0.12,0.18,0.01,0.17,0,72.7,9,2.4,60,1193,79,5.65,77,414,3.0,0,1.2,0,0.67,0.4,0.43,0.14,0.8,1.65,47,0],
 "salt":[0,0,0,0,0,0,0,0,0,0,0,0,38758,8,24,0.33,1,0,0.1,0,0,0,0,0,0,0,0,0,0,0],
 "vinegar":[19,0.04,0,0,0,0,0,0,0,0.27,0,0,8,39,6,0.45,4,8,0.03,0,0.5,0,0,0,0,0,0,0,0,0],
 "veg_broth":[5,0.2,0.1,0.03,0.03,0.02,0,0.02,0,0.9,0,0.4,290,20,3,0.1,2,3,0,30,0,0,0,0,0,0.01,0.1,0.01,1,0],
 "chicken_broth":[7,1.0,0.2,0.06,0.08,0.04,0,0.04,1,0.5,0,0.2,160,85,4,0.1,2,30,0.05,0,0,0,0,0,0.01,0.03,0.6,0.02,2,0.05],
 "orzo":[371,13,1.5,0.28,0.17,0.56,0.02,0.54,0,74.7,3.2,2.7,6,223,21,3.3,53,189,1.4,0,0,0,0.11,0.1,0.89,0.4,7.2,0.14,237,0],
 "zucchini":[17,1.2,0.3,0.08,0.01,0.13,0.05,0.08,0,3.1,1.0,2.5,8,261,16,0.37,18,38,0.32,10,17.9,0,0.12,4.3,0.05,0.09,0.45,0.16,24,0],
 "bell_pepper":[31,1.0,0.3,0.03,0,0.07,0.03,0.04,0,6.0,2.1,4.2,4,211,7,0.43,12,26,0.25,157,128,0,1.58,4.9,0.05,0.09,1.0,0.29,46,0],
 "carrot":[41,0.9,0.24,0.04,0.01,0.12,0,0.12,0,9.6,2.8,4.7,69,320,33,0.3,12,35,0.24,835,5.9,0,0.66,13.2,0.07,0.06,0.98,0.14,19,0],
 "celery":[14,0.7,0.17,0.04,0.03,0.08,0,0.08,0,3.0,1.6,1.3,80,260,40,0.2,11,24,0.13,22,3.1,0,0.27,29.3,0.02,0.06,0.32,0.07,36,0],
 "sweet_potato":[86,1.6,0.05,0.02,0,0.01,0,0.01,0,20.1,3.0,4.2,55,337,30,0.6,25,47,0.3,709,2.4,0,0.26,1.8,0.08,0.06,0.56,0.21,11,0],
 "pita":[262,9.8,2.6,0.4,0.35,1.05,0.04,1.0,0,55,7.4,0.8,527,170,15,3.1,69,180,1.5,0,0,0,0.6,0,0.34,0.08,2.8,0.27,35,0],
 "tahini":[595,17,53.8,7.5,20.3,23.6,0.4,23.2,0,21.2,9.3,0.5,115,414,426,8.95,95,732,4.6,3,0,0,0.25,0,1.22,0.47,5.45,0.15,98,0],
 "potato":[77,2.0,0.1,0.03,0,0.04,0.01,0.03,0,17.5,2.1,0.8,6,425,12,0.8,23,57,0.3,0,19.7,0,0.01,2,0.08,0.03,1.05,0.3,15,0],
 "green_beans":[31,1.8,0.2,0.05,0.01,0.11,0.04,0.06,0,7.0,2.7,3.3,6,211,37,1.03,25,38,0.24,35,12.2,0,0.41,43,0.08,0.1,0.73,0.14,33,0],
 "almonds":[579,21.2,49.9,3.8,31.6,12.3,0,12.3,0,21.6,12.5,4.4,1,733,269,3.7,270,481,3.1,0,0,0,25.6,0,0.21,1.14,3.6,0.14,44,0],
 "pear":[57,0.36,0.14,0.02,0.08,0.09,0,0.03,0,15.2,3.1,9.8,1,116,9,0.18,7,12,0.1,1,4.3,0,0.12,4.4,0.01,0.03,0.16,0.03,7,0],
 "honey":[304,0.3,0,0,0,0,0,0,0,82.4,0.2,82.1,4,52,6,0.42,2,4,0.22,0,0.5,0,0,0,0,0.04,0.12,0.02,2,0],
 "walnuts":[654,15.2,65.2,6.1,8.9,47.2,9.1,38.1,0,13.7,6.7,2.6,2,441,98,2.9,158,346,3.1,1,1.3,0,0.7,2.7,0.34,0.15,1.1,0.54,98,0],
 "cucumber":[15,0.65,0.11,0.04,0.01,0.03,0.01,0.03,0,3.6,0.5,1.7,2,147,16,0.28,13,24,0.2,5,2.8,0,0.03,16.4,0.03,0.03,0.1,0.04,7,0],
 "dill":[43,3.5,1.1,0.06,0.8,0.1,0,0.1,0,7,2.1,0,61,738,208,6.6,55,66,0.9,386,85,0,0,0,0.06,0.3,1.6,0.19,150,0],
 "flour":[364,10.3,1.0,0.16,0.09,0.4,0.02,0.4,0,76.3,2.7,0.27,2,107,15,4.6,22,108,0.7,0,0,0,0.06,0.3,0.79,0.49,5.9,0.04,183,0],
 "sugar":[387,0,0,0,0,0,0,0,0,100,0,100,1,2,1,0.05,0,0,0,0,0,0,0,0,0,0.02,0,0,0,0],
 "baking_powder":[53,0,0,0,0,0,0,0,0,27.7,0.2,0,10600,20,5876,11,27,7900,0,0,0,0,0,0,0,0,0,0,0,0],
 "apple_cider":[46,0.1,0.13,0.02,0.01,0.04,0.01,0.03,0,11.3,0.2,9.6,4,101,8,0.12,5,7,0.02,0,0.9,0,0.01,0,0.02,0.02,0.07,0.02,0,0],
 "applesauce":[42,0.17,0.1,0.02,0,0.03,0.01,0.02,0,11.3,1.1,9.4,2,74,3,0.12,3,6,0.03,1,0.5,0,0.2,0.6,0.03,0.03,0.08,0.03,1,0],
 "apple":[48,0.27,0.13,0.02,0.01,0.04,0.01,0.03,0,12.8,1.3,10.1,0,90,5,0.07,4,11,0.05,2,4,0,0.05,0.6,0.02,0.03,0.09,0.04,0,0],
 "brown_sugar":[380,0.12,0,0,0,0,0,0,0,98.1,0,97,28,133,83,0.71,9,4,0.03,0,0,0,0,0,0.01,0,0.08,0.04,1,0],
 "veg_oil":[884,0,100,7.4,63.3,28.1,9.1,18.6,0,0,0,0,0,0,0,0,0,0,0,0,0,0,17.5,71.3,0,0,0,0,0,0],
 "allspice":[263,6.1,8.7,2.6,0.7,2.4,0,2.4,0,72.1,21.6,0,77,1044,661,7.06,135,113,1.0,27,39.2,0,0,0,0.1,0.06,2.86,0.21,36,0],
 "cloves":[274,6,13,4,1.4,3.6,0,3.6,0,65.5,33.9,2.4,277,1020,632,11.8,259,104,2.3,8,0.2,0,8.8,141.8,0.16,0.22,1.56,0.39,25,0],
 "nutmeg":[525,5.8,36.3,25.9,3.2,0.35,0,0.35,0,49.3,20.8,3,16,350,184,3.04,183,213,2.15,5,3,0,0,0,0.35,0.06,1.3,0.16,76,0],
 "baking_soda":[0,0,0,0,0,0,0,0,0,0,0,0,27360,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
 "butter":[717,0.85,81.1,51.4,21,3,0.3,2.7,215,0.06,0,0.06,11,24,24,0.02,2,24,0.09,684,0,0,2.3,7,0.01,0.03,0.04,0,3,0.17],
 "milk":[61,3.15,3.25,1.87,0.81,0.2,0.08,0.12,10,4.8,0,5.05,43,132,113,0.03,10,84,0.37,46,0,1.3,0.07,0.3,0.05,0.17,0.09,0.04,5,0.45],
 "yeast":[325,40.4,7.6,1.0,4.3,0,0,0,0,41.2,26.9,0,51,955,30,2.17,54,637,7.94,0,0.3,0,0,0,10.99,4.0,40.2,1.5,2340,0.04],
 "vanilla":[288,0.06,0.06,0.01,0.01,0,0,0,0,12.7,0,12.7,9,148,11,0.12,12,6,0.11,0,0,0,0,0,0.01,0.1,0.43,0.03,0,0],
 "maple_syrup":[260,0.04,0.06,0.01,0.02,0.01,0,0.01,0,67,0,60.5,12,212,102,0.11,21,2,1.47,0,0,0,0,0,0.07,1.27,0.08,0,0,0],
 "bacon":[541,37,42,14,18.5,4.5,0.3,4.2,110,1.4,0,0,1717,565,11,1.4,34,533,3.5,11,0,0.4,0.3,0,0.4,0.25,10.6,0.35,2,1.2],
 "cornstarch":[381,0.26,0.05,0.01,0.02,0.03,0,0.03,0,91.3,0.9,0,9,3,2,0.47,3,13,0.06,0,0,0,0,0,0,0,0,0,0,0],
 "mixed_berries":[45,0.8,0.4,0.02,0.05,0.2,0.06,0.12,0,10.5,3.2,6.5,1,120,15,0.4,13,17,0.2,3,30,0,0.6,10,0.03,0.03,0.5,0.05,20,0],
 "oats":[379,13.2,6.5,1.1,1.98,2.3,0.1,2.2,0,67.7,10.1,1,6,362,52,4.3,138,410,3.6,0,0,0,0.42,2,0.46,0.16,1.1,0.1,32,0],
 "almond_butter":[614,21,55.5,4.2,32.6,13.6,0,13.6,0,18.8,10.3,4.4,7,748,347,3.5,279,508,3.3,0,0,0,24.2,0,0.04,0.94,3.2,0.1,53,0],
 "coconut_oil":[892,0,99,82.5,6.3,1.7,0,1.7,0,0,0,0,0,0,1,0.05,0,0,0.02,0,0,0,0.1,0.6,0,0,0,0,0,0],
 "banana":[89,1.09,0.33,0.11,0.03,0.07,0.03,0.05,0,22.8,2.6,12.2,1,358,5,0.26,27,22,0.15,3,8.7,0,0.1,0.5,0.03,0.07,0.67,0.37,20,0],
 "dates":[277,1.81,0.15,0,0,0,0,0,0,75,6.7,66.5,1,696,64,0.9,54,62,0.44,7,0,0,0.05,2.7,0.05,0.06,1.61,0.25,15,0],
 "dried_figs":[249,3.3,0.93,0.15,0.16,0.35,0,0.35,0,63.9,9.8,47.9,10,680,162,2.03,68,67,0.55,0,1.2,0,0.35,15.6,0.09,0.08,0.62,0.11,9,0],
 "pomegranate_juice":[54,0.15,0.29,0.08,0.05,0.06,0,0.06,0,13.1,0.1,12.7,9,214,11,0.1,7,11,0.09,0,0.1,0,0.38,10.4,0.02,0.03,0.23,0.04,24,0],
 "orange":[47,0.94,0.12,0.02,0.02,0.03,0.01,0.02,0,11.8,2.4,9.4,0,181,40,0.1,10,14,0.07,11,53.2,0,0.18,0,0.09,0.04,0.28,0.06,30,0],
 "stirfry_veg":[30,2.0,0.2,0.04,0.02,0.1,0.05,0.05,0,6,2.4,2.2,25,230,35,0.6,18,45,0.3,120,40,0,0.6,60,0.05,0.08,0.6,0.15,45,0],
 "rice_cooked":[130,2.7,0.3,0.08,0.09,0.08,0.02,0.06,0,28.2,0.4,0.05,1,35,10,1.2,12,43,0.49,0,0,0,0.04,0,0.16,0.01,1.5,0.09,58,0],
 "soy_sauce":[53,8.1,0.6,0.07,0.1,0.25,0.03,0.22,0,4.9,0.8,0.4,5493,435,33,1.45,74,125,0.4,0,0,0,0,0,0.06,0.15,3.95,0.2,18,0],
 "sesame_oil":[884,0,100,14.2,39.7,41.7,0.3,41.3,0,0,0,0,0,0,0,0,0,0,0,0,0,0,1.4,13.6,0,0,0,0,0,0],
 "chili_garlic":[50,1,0.5,0.07,0.05,0.25,0.01,0.24,0,10,1,5,2400,200,15,0.5,10,20,0.1,50,10,0,0.5,5,0.02,0.03,0.4,0.1,10,0],
 "ginger_ground":[335,9,4.2,2.6,0.5,0.9,0,0.9,0,71.6,14.1,3.4,27,1320,114,19.8,214,168,3.6,2,0.7,0,0,0.8,0.05,0.17,9.6,0.63,13,0],
 "sesame_seeds":[573,17.7,49.7,7,18.8,21.8,0.4,21.4,0,23.4,11.8,0.3,11,468,975,14.6,351,629,7.8,0,0,0,0.25,0,0.79,0.25,4.5,0.79,97,0],
 "tofu":[144,17.3,8.7,1.26,1.9,4.9,0.58,4.3,0,2.8,2.3,0.6,14,237,683,2.7,58,190,1.6,0,0.2,0,0.01,2.4,0.16,0.1,0.38,0.09,29,0],
 "quinoa":[368,14.1,6.1,0.7,1.6,3.3,0.26,2.98,0,64.2,7,0,5,563,47,4.6,197,457,3.1,1,0,0,2.4,0,0.36,0.32,1.5,0.49,184,0],
 "water":[0]*30,
 "lard":[902,0,100,39.2,45.1,11.2,1.0,10.2,95,0,0,0,0,0,0,0,0,0,0.11,0,0,2.5,0.6,0,0,0,0,0,0,0],
 "semolina":[360,12.7,1.05,0.15,0.12,0.43,0.02,0.41,0,72.8,3.9,0,1,186,17,4.4,47,136,1.05,0,0,0,0.26,0,0.81,0.57,6,0.1,183,0],
 "pasta_short":[371,13,1.5,0.28,0.17,0.56,0.02,0.54,0,75,3.2,2.7,6,223,21,3.3,53,189,1.4,0,0,0,0.11,0.1,0.89,0.4,7.2,0.14,237,0],
 "clams":[86,14.7,1,0.1,0.1,0.3,0.2,0,30,3,0,0,601,46,46,1.6,1,198,1.3,90,0,0,0.3,0.2,0.15,0.2,1.8,0.06,5,11.3],
 "hemp_seeds":[553,31.6,48.8,4.6,5.4,38.1,8.7,28.7,0,8.7,4,1.5,5,1200,70,7.9,700,1650,9.9,1,0.5,0,0.8,0,1.3,0.29,9.2,0.6,110,0],
 "sunflower_seeds":[582,19.3,49.8,5.2,9.5,32.9,0.07,32.8,0,24.1,11.1,2.7,3,850,70,3.8,129,1155,5.3,1,1.4,0,26.1,2.7,0.1,0.25,7,0.8,237,0],
 "onion_powder":[341,10.4,1,0.2,0.2,0.3,0,0.3,0,79,15.2,6.6,73,985,384,3.9,122,321,2.3,0,23.4,0,0.3,4,0.46,0.08,0.3,0.7,165,0],
 "thyme_dried":[276,9.1,7.4,2.7,0.5,1.2,0.2,0.4,0,63.9,37,1.7,55,814,1890,124,220,201,6.2,190,50,0,7.5,1715,0.5,0.4,4.9,0.55,274,0],
 "rosemary":[131,3.3,5.9,2.8,1.2,0.9,0.06,0.8,0,20.7,14.1,0,26,668,317,6.6,91,66,0.9,147,21.8,0,0,0,0.04,0.15,0.9,0.34,109,0],
 "oregano_fresh":[36,3,0.8,0.13,0.29,0.12,0.01,0.11,0,6.3,3.3,0.9,56,554,138,6.2,50,58,1.1,421,133,0,0.75,1640,0.09,0.1,1.3,0.09,152,0],
 "saffron":[300,12,10,1,3,3,0.3,2.5,0,55,30,3,50,1500,400,20,150,200,3,200,10,0,5,50,0.3,0.4,4,0.5,40,0],"ras_el_hanout":[300,12,10,1,3,3,0.3,2.5,0,55,30,3,50,1500,400,20,150,200,3,200,10,0,5,50,0.3,0.4,4,0.5,40,0],"berbere":[300,12,10,1,3,3,0.3,2.5,0,55,30,3,50,1500,400,20,150,200,3,200,10,0,5,50,0.3,0.4,4,0.5,40,0],"zaatar":[300,12,10,1,3,3,0.3,2.5,0,55,30,3,50,1500,400,20,150,200,3,200,10,0,5,50,0.3,0.4,4,0.5,40,0],"sumac":[300,12,10,1,3,3,0.3,2.5,0,55,30,3,50,1500,400,20,150,200,3,200,10,0,5,50,0.3,0.4,4,0.5,40,0],
 "herbs_mixed":[36,3,0.8,0.13,0.29,0.12,0.01,0.11,0,6.3,3.3,0.9,56,554,138,6.2,50,58,1.1,421,133,0,0.75,1640,0.09,0.1,1.3,0.09,152,0],
 "cinnamon_stick":[247,4,1.2,0.35,0.25,0.07,0.01,0.04,0,80.6,53.1,2.2,10,431,1002,8.3,60,64,1.8,15,3.8,0,2.3,31.2,0.02,0.04,1.3,0.16,6,0],
 "tomato_paste":[82,4.3,0.5,0.1,0.07,0.2,0.01,0.2,0,18.9,4.1,12.2,59,1014,36,3,42,83,0.6,76,22,0,4.3,11.4,0.06,0.15,3.1,0.22,12,0],
 "herbes":[276,9.1,7.4,2.7,0.5,1.2,0.2,0.4,0,63.9,37,1.7,55,814,1890,124,220,201,6.2,190,50,0,7.5,1715,0.5,0.4,4.9,0.55,274,0],
 "gnocchi":[150,3.3,0.4,0.1,0.1,0.1,0,0.1,0,32,1.5,0.5,400,250,10,0.6,15,50,0.3,0,5,0,0.1,1,0.08,0.03,1.3,0.2,10,0],
 "tomato_sauce":[50,1.4,1.5,0.2,0.3,0.6,0.02,0.6,0,8,1.9,5,440,315,25,0.8,18,30,0.2,30,6,0,1.6,7,0.04,0.06,1.2,0.12,12,0],
 "mozzarella":[280,22,22,13,6,0.8,0.1,0.7,79,2.2,0,1,400,76,505,0.44,20,354,2.9,179,0,0.4,0.19,2.3,0.03,0.28,0.1,0.04,7,2.3],
 "tomato":[18,0.9,0.2,0.03,0.03,0.08,0,0.08,0,3.9,1.2,2.6,5,237,10,0.27,11,24,0.17,42,13.7,0,0.54,7.9,0.04,0.02,0.59,0.08,15,0],
 "capers":[23,2.4,0.9,0.23,0.06,0.3,0.1,0.2,0,4.9,3.2,0.4,2348,40,40,1.7,33,10,0.3,7,4.3,0,0.9,24.6,0.02,0.14,0.65,0.02,23,0],
 "crab":[83,17.9,0.7,0.2,0.1,0.3,0.3,0,76,0,0,0,331,259,91,0.8,33,206,3.5,2,2.9,0,1.9,0.2,0.08,0.05,1.4,0.15,44,7.3],
 "angel_hair":[371,13,1.5,0.28,0.17,0.56,0.02,0.54,0,75,3.2,2.7,6,223,21,3.3,53,189,1.4,0,0,0,0.11,0.1,0.89,0.4,7.2,0.14,237,0],
 "mackerel":[205,18.6,13.9,3.3,5.5,3.4,2.7,0.2,70,0,0,0,90,314,12,1.6,76,217,0.6,50,0.4,16.1,1.5,5,0.18,0.31,9.1,0.4,1,8.7],
 "prosciutto":[250,25.9,15.9,5.3,7.6,2.2,0.1,1.9,86,0.3,0,0,2400,410,10,1,20,200,2.5,0,0,0.6,0.2,0,0.8,0.2,6,0.4,2,0.8],
 "peas_frozen":[77,5.2,0.4,0.07,0.04,0.19,0.03,0.16,0,13.6,4.5,5.2,108,153,22,1.5,22,77,0.7,105,18,0,0.03,24.8,0.25,0.1,2.1,0.11,59,0],
 "ground_pork":[263,16.9,21.2,7.9,9.4,1.9,0.07,1.7,72,0,0,0,56,287,14,0.88,19,175,2.2,2,0.7,0.5,0.2,0,0.73,0.24,4.3,0.33,5,0.5],
 "wood_chips":[0]*30,
 "shrimp":[85,20.1,0.5,0.1,0.07,0.15,0.1,0.02,161,0,0,0,119,264,64,0.2,22,214,1.3,0,0,0,1.3,0,0.02,0.02,0.5,0.1,3,1.1],
 "cauliflower":[25,1.9,0.3,0.13,0.03,0.02,0.01,0.01,0,5,2,1.9,30,299,22,0.42,15,44,0.27,0,48,0,0.08,15.5,0.05,0.06,0.5,0.18,57,0],
 "cauliflower_frozen":[25,1.9,0.3,0.13,0.03,0.02,0.01,0.01,0,5,2,1.9,30,299,22,0.42,15,44,0.27,0,48,0,0.08,15.5,0.05,0.06,0.5,0.18,57,0],
 "goat_cheese":[264,18.5,21,14.6,4.8,0.5,0.2,0.3,46,0,0,0,459,26,140,1.9,16,256,0.92,287,0,0.5,0.18,1.8,0.07,0.38,0.43,0.25,12,0.19],
 "scallion":[32,1.8,0.2,0.03,0.03,0.07,0.01,0.06,0,7.3,2.6,2.3,16,276,72,1.5,20,37,0.39,50,18.8,0,0.55,207,0.06,0.08,0.53,0.06,64,0],
 "egg_yolk":[322,15.9,26.5,9.6,11.7,4.2,0.4,3.5,1085,3.6,0,0.6,48,109,129,2.7,5,390,2.3,381,0,5.4,2.6,0.7,0.18,0.53,0.02,0.35,146,1.95],
 "mayo":[680,1,75,11.7,18.7,41.7,4.8,37,42,0.6,0,0.6,635,20,8,0.2,1,21,0.12,20,0,0.2,3.3,163,0.01,0.02,0,0.08,5,0.12],
 "white_vinegar":[18,0,0,0,0,0,0,0,0,0.04,0,0.04,2,2,6,0.03,1,4,0.01,0,0,0,0,0,0,0,0,0,0,0],
 "smoked_paprika":[282,14.1,12.9,2.1,1.7,7.8,0.5,7.3,0,54,34.9,10.3,68,2280,229,21.1,178,314,4.3,2463,0.9,0,29.1,80.3,0.33,1.23,10.1,2.14,49,0],
 "octopus":[82,14.9,1,0.23,0.16,0.23,0.16,0.01,48,2.2,0,0,230,350,53,5.3,30,186,1.7,45,5,0,1.2,0.1,0.03,0.04,2.1,0.36,16,20],
 "whole_tomatoes":[32,1.6,0.3,0.04,0.04,0.11,0,0.1,0,7.3,1.9,4.4,130,293,34,1.3,20,32,0.27,34,9.2,0,1.25,2.8,0.08,0.05,1.2,0.15,13,0],
 "orecchiette":[371,13,1.5,0.28,0.17,0.56,0.02,0.54,0,75,3.2,2.7,6,223,21,3.3,53,189,1.4,0,0,0,0.11,0.1,0.89,0.4,7.2,0.14,237,0],
 "pork_shoulder":[192,17.8,12.9,4.5,5.8,1.2,0.05,1.1,72,0,0,0,73,325,15,1.1,20,197,3.0,3,0.5,0.7,0.2,0,0.7,0.27,4.7,0.39,4,0.8],
 "thyme":[101,5.6,1.7,0.47,0.08,0.53,0,0,0,24.5,14,0,9,609,405,17.5,160,106,1.8,238,160,0,0,0,0.05,0.47,1.8,0.35,45,0],
 "diced_tomatoes":[32,1.6,0.3,0.04,0.04,0.11,0,0.1,0,7.3,1.9,4.4,130,293,34,1.3,20,32,0.27,34,9.2,0,1.25,2.8,0.08,0.05,1.2,0.15,13,0],
 "mussels":[86,11.9,2.2,0.43,0.51,0.6,0.45,0.03,28,3.7,0,0,286,320,26,3.95,34,197,1.6,48,8,0,0.55,0.1,0.16,0.21,1.6,0.05,42,12],
 "seafood_mix":[85,15,1.2,0.3,0.2,0.4,0.3,0.03,120,2.5,0,0,350,250,40,1.5,35,200,1.2,20,2,0,1,0.1,0.03,0.1,2,0.1,15,3],
 "arborio":[365,7.1,0.66,0.18,0.21,0.18,0.03,0.15,0,80,1.3,0.12,5,115,28,4.3,25,115,1.1,0,0,0,0.11,0.1,0.58,0.05,4.2,0.16,231,0],
 "pecorino":[387,31.8,26.9,17.1,7.4,0.6,0.3,0.3,104,3.6,0,0.8,1200,86,1064,0.8,41,760,2.7,120,0,0.5,0.2,2,0.04,0.37,0.08,0.09,7,1.1],
 "cilantro":[23,2.1,0.5,0.01,0.28,0.04,0,0.04,0,3.7,2.8,0.9,46,521,67,1.8,26,48,0.5,337,27,0,2.5,310,0.07,0.16,1.1,0.15,62,0],
 "powdered_sugar":[389,0,0,0,0,0,0,0,0,99.8,0,97.8,2,2,1,0.06,0,0,0,0,0,0,0,0,0,0,0,0,0,0],
 "phyllo":[299,7.1,6,1.5,3.3,0.8,0.04,0.7,0,52.6,1.9,0.2,483,75,11,3.2,19,74,0.5,0,0,0,0.2,1.6,0.47,0.31,4.2,0.03,140,0],
 "pie_crust":[462,3.3,26,10,11,3.7,0.4,3.2,8,52,1.4,3.4,456,70,15,2.1,10,42,0.25,0,0,0,0.4,6,0.36,0.25,3.4,0.03,85,0],
 "rotisserie":[190,27,8.5,2.4,3.3,1.9,0.1,1.7,90,0,0,0,400,220,15,1.2,24,190,2,40,0,0.2,0.3,2,0.06,0.2,8,0.4,6,0.3],
 "raisins":[299,3.1,0.5,0.06,0.05,0.04,0.01,0.04,0,79,3.7,59,11,749,50,1.9,32,101,0.22,0,2.3,0,0.12,3.5,0.1,0.12,0.77,0.17,5,0],
 "pine_nuts":[673,13.7,68.4,4.9,18.8,34.1,0.1,33.2,0,13,3.7,3.6,2,597,16,5.5,251,575,6.5,1,0.8,0,9.3,53.9,0.36,0.23,4.4,0.09,34,0],
 "anchovies":[210,28.9,9.7,2.2,3.8,2.6,2.1,0.4,85,0,0,0,3668,544,232,4.6,69,252,2.4,12,0,1.7,3.3,12.1,0.08,0.36,19.9,0.2,13,0.9],
 "sardines":[165,19.8,9.6,2.5,3.2,2.9,2.0,0.3,61,0,0,0,104,397,85,2.9,39,490,1.3,32,0,4.8,2,0.2,0.08,0.23,5.2,0.17,10,8.9],
 "sardines_canned":[208,24.6,11.5,1.5,3.9,5.1,1.5,3.5,142,0,0,0,307,397,382,2.9,39,490,1.3,32,0,4.8,2,2.6,0.08,0.23,5.2,0.17,10,8.9],
 "bay_leaf":[313,7.6,8.4,2.3,1.6,2.3,0.1,1.2,0,75,26,0,23,529,834,43,120,113,3.7,309,46.5,0,0,0,0.01,0.42,2,1.74,180,0],
 "avocado_oil":[884,0,100,11.6,70.6,13.5,1,12.5,0,0,0,0,0,0,0,0,0,0,0,0,0,0,14,0,0,0,0,0,0,0],
 "passata":[32,1.6,0.3,0.04,0.04,0.11,0,0.1,0,7.3,1.9,4.4,130,293,34,1.3,20,32,0.27,34,9.2,0,1.25,2.8,0.08,0.05,1.2,0.15,13,0],
 "tuna_oil":[198,29.1,8.2,1.5,2.9,2.9,0.2,2.6,18,0,0,0,354,207,13,1.4,31,311,0.9,23,0,6.7,0.9,44,0.04,0.08,12.4,0.11,5,2.2],
 "greens":[20,1.1,0.2,0.05,0.01,0.09,0.07,0.03,0,4.4,3.5,0.5,29,203,137,0.8,22,29,0.14,381,27,0,1.9,518,0.05,0.07,0.41,0.18,118,0],
 "chile_fresh":[29,0.9,0.4,0.09,0.03,0.2,0.04,0.16,0,6.5,2.8,4.1,3,248,12,0.25,15,26,0.14,54,119,0,3.6,18.5,0.04,0.07,1.3,0.42,27,0],
 "chili_powder":[282,13.5,14.3,2.5,3.2,6.1,0.5,5.6,0,49.7,34.8,7.2,2867,1950,330,17.3,149,300,4.3,1483,0.7,0,38,105.7,0.25,0.94,11.6,3.67,28,0],
 "pork_tenderloin":[120,21,3.5,1.2,1.4,0.5,0.02,0.4,65,0,0,0,53,399,5,1,27,247,1.9,2,0.6,0.5,0.1,0.6,1,0.34,6.7,0.78,5,0.5],
 "bread":[271,8.8,3.5,0.8,0.7,1.4,0.1,1.3,0,50,2.7,4.3,584,110,78,2.9,27,103,0.9,0,0,0,0.3,0.4,0.47,0.29,4.4,0.05,100,0],
 "breadcrumbs":[395,13.4,5.3,1.2,1,2.1,0.1,2,0,72,4.5,6.2,732,196,183,4.8,43,165,1.5,0,0,0,0.1,6,0.8,0.33,6.6,0.1,111,0],
 "rice_dry":[365,7.1,0.66,0.18,0.21,0.18,0.03,0.15,0,80,1.3,0.12,5,115,28,4.3,25,115,1.1,0,0,0,0.11,0.1,0.58,0.05,4.2,0.16,231,0],
 "coconut_milk":[197,2,21,18.9,0.9,0.2,0,0.2,0,2.8,0,2.8,13,220,18,3.3,46,96,0.7,0,1,0,0.15,0.1,0.02,0,0.6,0.03,14,0],
 "curry_powder":[325,14,14,2.2,5.6,2.6,0.6,2.0,0,58,53,2.8,52,1170,525,19,255,367,4.7,48,0.7,0,22,100,0.18,0.28,3.3,0.1,56,0],
 "broccoli_frozen":[28,3,0.3,0.05,0.02,0.15,0.1,0.04,0,5.4,3,1.5,24,212,33,0.6,17,50,0.3,40,40,0,0.8,88,0.06,0.08,0.45,0.13,56,0],
 "corn_frozen":[88,3.0,0.8,0.12,0.2,0.4,0.01,0.4,0,20.7,2,3.2,1,233,3,0.5,22,80,0.6,10,3.5,0,0.06,0.3,0.03,0.06,1.6,0.1,35,0],
 "green_olives":[145,1,15.3,2,11.3,1.3,0.1,1.2,0,3.8,3.3,0.5,1556,42,52,0.5,11,4,0.04,20,0,0,3.8,1.4,0.02,0.01,0.24,0.03,3,0],
 "white_wine_vinegar":[19,0.04,0,0,0,0,0,0,0,0.27,0,0,8,39,6,0.45,4,8,0.03,0,0.5,0,0,0,0,0,0,0,0,0],
 "mustard":[137,6,9,0.5,6,2,0.8,1.2,0,8,4,2,1100,140,90,1.5,50,120,0.6,3,0,0,0.5,1.4,0.1,0.05,0.5,0.06,7,0],
 "shallot":[72,2.5,0.1,0.02,0.01,0.04,0,0.04,0,16.8,3.2,7.9,12,334,37,1.2,21,60,0.4,60,8,0,0.04,0.8,0.06,0.02,0.2,0.35,34,0],
 "tarragon":[50,4,1,0.25,0.05,0.5,0.1,0.4,0,8,2,0,10,400,150,4,45,40,0.5,20,10,0,0,0,0.05,0.2,1,0.4,40,0],
 "fennel":[31,1.2,0.2,0.09,0.07,0.17,0.01,0.16,0,7.3,3.1,3.9,52,414,49,0.73,17,50,0.2,48,12,0,0.58,62.8,0.01,0.03,0.64,0.05,27,0],
 "smoked_trout":[166,24,7.5,1.6,2.6,2.3,1.5,0.4,62,0,0,0,600,375,40,0.4,30,270,0.6,50,2,10,1.5,0.1,0.1,0.2,6,0.35,15,5.5],
 "squid":[92,15.6,1.4,0.36,0.11,0.52,0.49,0.02,233,3.1,0,0,44,246,32,0.68,33,221,1.5,10,4.7,0,1.2,0,0.02,0.41,2.2,0.06,5,1.3],
 "lime_juice":[25,0.4,0.07,0.01,0.01,0.02,0.01,0.01,0,8.4,0.4,1.7,2,117,14,0.09,8,14,0.08,2,30,0,0.22,0.6,0.02,0.02,0.14,0.04,10,0],
 "chicken_skin_on":[221,16.5,16.6,4.8,6.9,3.6,0.15,3.2,98,0,0,0,84,198,9,0.8,19,163,1.5,25,0,0.1,0.25,1.5,0.08,0.17,4.6,0.29,6,0.4],
 "white_wine":[82,0.1,0,0,0,0,0,0,0,2.6,0,1,5,71,9,0.27,10,18,0.12,0,0,0,0,0.4,0.005,0.015,0.1,0.05,1,0],
 "dried_apricots":[241,3.4,0.5,0.02,0.07,0.07,0,0.07,0,62.6,7.3,53.4,10,1162,55,2.7,32,71,0.39,180,1,0,4.3,3.1,0.015,0.07,2.6,0.14,10,0],
 "ginger_fresh":[80,1.8,0.75,0.2,0.15,0.15,0.03,0.12,0,17.8,2,1.7,13,415,16,0.6,43,34,0.34,0,5,0,0.26,0.1,0.025,0.034,0.75,0.16,11,0],
 "lemon_zest":[47,1.5,0.3,0.04,0.01,0.09,0.03,0.06,0,16,10.6,4.2,6,160,134,0.8,15,12,0.25,3,129,0,0.25,0,0.06,0.08,0.4,0.17,13,0],
 "mint":[44,3.3,0.7,0.19,0.03,0.4,0.33,0.07,0,8.4,6.8,0,30,458,199,11.9,63,60,1.1,203,13.3,0,0,0,0.08,0.18,0.95,0.16,105,0],
 "spaghetti":[371,13,1.5,0.28,0.17,0.56,0.02,0.54,0,75,3.2,2.7,6,223,21,3.3,53,189,1.4,0,0,0,0.11,0.1,0.89,0.4,7.2,0.14,237,0],
 "provolone":[351,25.6,26.6,17.1,7.4,0.77,0.24,0.53,69,2.1,0,0.6,876,138,756,0.52,28,496,3.2,237,0,0.5,0.23,2.2,0.02,0.32,0.16,0.07,10,1.46],
 "parmesan":[392,35.8,25.8,16.4,7.5,1.1,0.4,0.6,68,3.2,0,0.8,1529,92,1184,0.82,44,694,2.75,207,0,0.5,0.22,1.7,0.04,0.33,0.27,0.09,7,1.2],
 "basil":[23,3.2,0.6,0.04,0.09,0.39,0.32,0.07,0,2.7,1.6,0.3,4,295,177,3.2,64,56,0.81,264,18,0,0.8,415,0.03,0.08,0.9,0.16,68,0],
 "peanut_butter":[597,22.2,51.4,10.5,25.3,12.4,0.08,12.3,0,22.3,5.0,10.5,459,557,49,1.7,168,335,2.8,0,0,0,9.1,0.3,0.08,0.11,13.1,0.44,87,0],
 "lentils":[352,24.6,1.1,0.15,0.19,0.53,0.11,0.42,0,63.4,10.7,2.0,6,677,35,6.5,47,281,3.3,2,4.5,0,0.49,5,0.87,0.21,2.6,0.54,479,0],
 "pepitas":[559,30.2,49,8.7,16.2,21,0.12,20.7,0,10.7,6.0,1.4,7,809,46,8.8,592,1233,7.8,16,1.9,0,2.2,7.3,0.27,0.15,5.0,0.14,58,0],
 "soy_yogurt":[50,4.0,2.5,0.4,0.5,1.3,0.15,1.1,0,3.5,0.5,1.0,30,150,120,0.6,20,50,0.3,0,0,1.0,0.1,2,0.05,0.2,0.2,0.05,10,0.4],
}
# flags used by the app for diets/avoid: meat poultry fish shellfish egg dairy gluten grain legume sugar honey nut sesame fodmap liq
F = {
 "chicken_thigh":["poultry"],"chicken_breast":["poultry"],"salmon":["fish"],"turkey":["poultry"],"egg":["egg"],
 "feta":["dairy"],"greek_yogurt":["dairy"],"yogurt":["dairy"],"chickpeas":["legume","fodmap"],"red_lentils":["legume","fodmap"],
 "onion":["fodmap"],"garlic":["fodmap"],"garlic_powder":["fodmap"],"orzo":["grain","gluten","fodmap"],"pita":["grain","gluten","fodmap"],
 "flour":["grain","gluten","fodmap"],"sugar":["sugar"],"honey":["honey","fodmap"],"pear":["fodmap"],"tahini":["sesame"],
 "almonds":["nut"],"apple_cider":["fodmap","liq"],"applesauce":["fodmap"],"apple":["fodmap"],"brown_sugar":["sugar"],"veg_oil":["liq"],"butter":["dairy"],"milk":["dairy","liq"],"vanilla":["liq"],"maple_syrup":["sugar","liq"],"bacon":["meat"],"rice_cooked":["grain"],"soy_sauce":["gluten","legume"],"sesame_oil":["sesame","liq"],"sesame_seeds":["sesame"],"tofu":["legume"],"quinoa":["grain"],"pomegranate_juice":["liq"],"dates":["fodmap"],"dried_figs":["fodmap"],"oats":["grain"],"almond_butter":["nut"],"walnuts":["nut"],"chicken_broth":["poultry","liq"],"veg_broth":["liq"],"olive_oil":["liq"],
 "lemon_juice":["liq"],"clams":["shellfish"],"lard":["meat"],"semolina":["grain","gluten"],"pasta_short":["grain","gluten","fodmap"],"hemp_seeds":["nut"],"sunflower_seeds":["nut"],"onion_powder":["fodmap"],"gnocchi":["grain","gluten"],"mozzarella":["dairy"],"crab":["shellfish"],"angel_hair":["grain","gluten","fodmap"],"mackerel":["fish"],"prosciutto":["meat"],"peas_frozen":["legume"],"ground_pork":["meat"],"shrimp":["shellfish"],"cauliflower":["fodmap"],"cauliflower_frozen":["fodmap"],"goat_cheese":["dairy"],"scallion":["fodmap"],"egg_yolk":["egg"],"mayo":["egg"],"white_vinegar":["liq"],"octopus":["shellfish"],"orecchiette":["grain","gluten","fodmap"],"pork_shoulder":["meat"],"mussels":["shellfish"],"seafood_mix":["shellfish"],"arborio":["grain"],"pecorino":["dairy"],"powdered_sugar":["sugar"],"phyllo":["grain","gluten"],"pie_crust":["grain","gluten"],"rotisserie":["poultry"],"raisins":["fodmap"],"pine_nuts":["nut"],"anchovies":["fish"],"sardines":["fish"],"sardines_canned":["fish"],"avocado_oil":["liq"],"tuna_oil":["fish"],"pork_tenderloin":["meat"],"bread":["grain","gluten"],"breadcrumbs":["grain","gluten"],"rice_dry":["grain"],"coconut_milk":["liq"],"white_wine_vinegar":["liq"],"shallot":["fodmap"],"fennel":["fodmap"],"smoked_trout":["fish"],"squid":["shellfish"],"lime_juice":["liq"],"chicken_skin_on":["poultry"],"white_wine":["liq"],"dried_apricots":["fodmap"],"spaghetti":["grain","gluten","fodmap"],"provolone":["dairy"],"parmesan":["dairy"],"peanut_butter":["nut","legume"],"lentils":["legume","fodmap"],"soy_yogurt":["legume"],"vinegar":["liq"],"water":["liq"],
}

def I(name,q,u,g,key,opt=False,ng=None): return dict(n=name,q=q,u=u,g=g,k=key,opt=opt,ng=ng)  # ng: grams actually eaten (e.g. frying oil absorbed), for nutrition only

R = []
def add(id,title,cat,serves,active,total,icon,ing,steps,notes="",yu="servings",src="Claude",med=True,url=None,default=None,page=None):
    R.append(dict(id=id,title=title,cat=cat,serves=serves,active=active,total=total,icon=icon,ing=ing,steps=steps,notes=notes,yu=yu,src=src,med=med,url=url,default=default,page=page))

add("lemon-chicken-chickpeas","Lemon Chicken with Chickpeas & Spinach","entrees",2,15,35,"skillet",[
 I("boneless skinless chicken thighs",0.75,"lb",340,"chicken_thigh"),
 I("olive oil",1,"tbsp",13.5,"olive_oil"),
 I("yellow onion, sliced",1,"",110,"onion"),
 I("garlic cloves, minced",3,"",9,"garlic"),
 I("canned chickpeas, drained and rinsed",1,"can (15 oz)",240,"chickpeas"),
 I("low-sodium chicken broth",0.5,"cup",120,"chicken_broth"),
 I("baby spinach",3,"cup",90,"spinach"),
 I("lemon juice",2,"tbsp",30,"lemon_juice"),
 I("dried oregano",1,"tsp",1,"oregano"),
 I("paprika",1,"tsp",2.3,"paprika"),
 I("salt",0.75,"tsp",4.5,"salt"),
 I("black pepper",0.25,"tsp",0.6,"black_pepper")],[
 ("Season the chicken","Pat {0} dry. Rub with {8}, {9}, {10} and {11}.",0),
 ("Sear the chicken","Heat {1} in a large skillet over medium-high heat. Cook the chicken about 5 minutes per side, until browned and 165°F inside. Move to a plate.",600),
 ("Cook the aromatics","Turn the heat to medium. Add {2} and cook until soft, 4–5 minutes. Add {3} and cook 1 minute.",300),
 ("Simmer","Add {4} and {5}, scraping up the browned bits. Return the chicken and its juices to the pan. Simmer 5 minutes.",300),
 ("Finish","Stir in {6} until wilted, about 1 minute. Stir in {7}. Taste and adjust salt.",60)])

add("salmon-tomatoes-olives","Baked Salmon with Tomatoes & Olives","entrees",2,10,25,"fish",[
 I("salmon fillets (6 oz each)",2,"",340,"salmon"),
 I("cherry tomatoes",1.5,"cup",225,"cherry_tomatoes"),
 I("kalamata olives, pitted and halved",0.25,"cup",35,"olives"),
 I("garlic cloves, sliced",2,"",6,"garlic"),
 I("olive oil",1.5,"tbsp",20,"olive_oil"),
 I("dried oregano",0.5,"tsp",0.5,"oregano"),
 I("salt",0.5,"tsp",3,"salt"),
 I("black pepper",0.25,"tsp",0.6,"black_pepper"),
 I("lemon juice",1,"tbsp",15,"lemon_juice"),
 I("fresh parsley, chopped",2,"tbsp",8,"parsley")],[
 ("Heat the oven","Heat the oven to 425°F (220°C).",0),
 ("Prepare the tray","On a rimmed baking sheet, toss {1}, {2} and {3} with half of the {4}. Push to the edges of the tray.",0),
 ("Season the salmon","Place {0} in the middle of the tray. Brush with the remaining oil. Season with {5}, {6} and {7}.",0),
 ("Bake","Bake 12–15 minutes, until the salmon flakes easily and the tomatoes have burst.",840),
 ("Finish","Spoon {8} over the salmon and scatter {9} on top.",0)])

add("shakshuka-feta","Shakshuka with Feta","entrees",2,10,30,"skillet",[
 I("olive oil",1,"tbsp",13.5,"olive_oil"),
 I("yellow onion, diced",1,"",110,"onion"),
 I("red bell pepper, diced",1,"",120,"bell_pepper"),
 I("garlic cloves, minced",3,"",9,"garlic"),
 I("ground cumin",1,"tsp",2.1,"cumin"),
 I("paprika",1,"tsp",2.3,"paprika"),
 I("cayenne pepper",0.125,"tsp",0.2,"cayenne"),
 I("crushed tomatoes",1,"can (14.5 oz)",411,"crushed_tomatoes"),
 I("salt",0.5,"tsp",3,"salt"),
 I("large eggs",4,"",200,"egg"),
 I("feta, crumbled",0.25,"cup",38,"feta"),
 I("fresh parsley, chopped",2,"tbsp",8,"parsley"),
 I("whole wheat pitas",2,"",128,"pita")],[
 ("Soften the vegetables","Heat {0} in a medium skillet over medium heat. Add {1} and {2}. Cook until soft, 6–7 minutes.",420),
 ("Add the spices","Add {3}, {4}, {5} and {6}. Stir for 1 minute.",60),
 ("Simmer the sauce","Add {7} and {8}. Simmer until thickened, about 10 minutes.",600),
 ("Cook the eggs","Make a small well in the sauce for each egg and crack {9} into the wells. Cover and cook until the whites are set and the yolks are still soft, 6–8 minutes.",480),
 ("Finish","Top with {10} and {11}. Serve with {12}, warmed.",0)])

add("turkey-zucchini-orzo","Turkey & Zucchini Orzo","entrees",2,20,25,"bowl",[
 I("olive oil",1,"tbsp",13.5,"olive_oil"),
 I("93% lean ground turkey",0.5,"lb",227,"turkey"),
 I("salt",0.5,"tsp",3,"salt"),
 I("black pepper",0.25,"tsp",0.6,"black_pepper"),
 I("yellow onion, diced",0.5,"",55,"onion"),
 I("medium zucchini, diced",1,"",200,"zucchini"),
 I("garlic cloves, minced",2,"",6,"garlic"),
 I("dried oregano",1,"tsp",1,"oregano"),
 I("dry orzo",0.66,"cup",113,"orzo"),
 I("low-sodium chicken broth",1.5,"cup",360,"chicken_broth"),
 I("baby spinach",2,"cup",60,"spinach"),
 I("lemon juice",1,"tbsp",15,"lemon_juice"),
 I("feta, crumbled",0.25,"cup",38,"feta")],[
 ("Brown the turkey","Heat {0} in a deep skillet over medium-high heat. Add {1}, {2} and {3}. Cook, breaking it up, 5–6 minutes.",360),
 ("Add the vegetables","Add {4} and {5}. Cook 4 minutes. Add {6} and {7} and cook 1 minute.",300),
 ("Cook the orzo","Stir in {8} and {9}. Bring to a boil, cover, and simmer on low, stirring now and then, until the orzo is tender and the liquid is absorbed, about 10 minutes.",600),
 ("Finish","Stir in {10} until wilted, then {11}. Top with {12}.",0)])

add("chickpea-sweet-potato-pitas","Spiced Chickpea & Sweet Potato Pitas","lunches",2,10,35,"wrap",[
 I("sweet potato, cut into ½-inch cubes",1,"",200,"sweet_potato"),
 I("canned chickpeas, drained and rinsed",1,"can (15 oz)",240,"chickpeas"),
 I("olive oil",1,"tbsp",13.5,"olive_oil"),
 I("ground cumin",1,"tsp",2.1,"cumin"),
 I("paprika",1,"tsp",2.3,"paprika"),
 I("garlic powder",0.5,"tsp",1.5,"garlic_powder"),
 I("salt",0.5,"tsp",3,"salt"),
 I("plain Greek yogurt",0.33,"cup",80,"greek_yogurt"),
 I("lemon juice",1,"tbsp",15,"lemon_juice"),
 I("garlic clove, grated",1,"",3,"garlic"),
 I("whole wheat pitas",2,"",128,"pita"),
 I("baby spinach",1,"cup",30,"spinach")],[
 ("Heat the oven","Heat the oven to 425°F (220°C).",0),
 ("Roast","On a baking sheet, toss {0} and {1} with {2}, {3}, {4}, {5} and {6}. Roast 25 minutes, stirring once halfway.",1500),
 ("Make the sauce","Stir together {7}, {8} and {9}.",0),
 ("Assemble","Warm {10}. Fill with {11}, the roasted mixture and the sauce.",0)],
 notes="Keeps 3 days in the fridge. Store the sauce separately.")

add("greek-chicken-pitas","Greek Chicken Pitas","lunches",2,15,30,"wrap",[
 I("boneless skinless chicken breast, thinly sliced",0.5,"lb",227,"chicken_breast"),
 I("olive oil",1,"tbsp",13.5,"olive_oil"),
 I("lemon juice",1,"tbsp",15,"lemon_juice"),
 I("dried oregano",1,"tsp",1,"oregano"),
 I("garlic powder",0.5,"tsp",1.5,"garlic_powder"),
 I("salt",0.5,"tsp",3,"salt"),
 I("black pepper",0.25,"tsp",0.6,"black_pepper"),
 I("plain Greek yogurt",0.33,"cup",80,"greek_yogurt"),
 I("cucumber, diced",0.5,"cup",65,"cucumber"),
 I("fresh dill, chopped",1,"tbsp",1,"dill"),
 I("whole wheat pitas",2,"",128,"pita"),
 I("cherry tomatoes, halved",0.5,"cup",75,"cherry_tomatoes"),
 I("red onion, thinly sliced",0.25,"cup",40,"onion")],[
 ("Marinate","Toss {0} with {1}, {2}, {3}, {4}, {5} and {6}. Rest 10 minutes, or cover and refrigerate overnight.",600),
 ("Cook the chicken","Cook in a skillet over medium-high heat, 3–4 minutes per side, until 165°F inside.",420),
 ("Make the sauce","Stir together {7}, half of the {8} and {9}.",0),
 ("Assemble","Warm {10}. Fill with the chicken, the remaining cucumber, {11}, {12} and the sauce.",0)],
 notes="Chicken keeps 3 days in the fridge. Assemble just before eating.")

add("red-lentil-pumpkin-soup","Spiced Red Lentil & Pumpkin Soup with Yogurt","soups",2,10,35,"pot",[
 I("olive oil",2,"tbsp",27,"olive_oil"),
 I("yellow onion, diced",1,"",110,"onion"),
 I("garlic cloves, minced",3,"",9,"garlic"),
 I("ground cumin",1,"tsp",2.1,"cumin"),
 I("turmeric",0.5,"tsp",1.5,"turmeric"),
 I("cayenne pepper",0.25,"tsp",0.45,"cayenne"),
 I("paprika",1,"tsp",2.3,"paprika"),
 I("dried red lentils",0.75,"cup",144,"red_lentils"),
 I("canned pumpkin puree",1,"cup",245,"pumpkin"),
 I("vegetable broth or water",3,"cup",720,"veg_broth"),
 I("coarse sea salt",1,"tsp",4.8,"salt"),
 I("red wine vinegar",1,"tsp",5,"vinegar"),
 I("plain yogurt",0.25,"cup",61,"yogurt"),
 I("crushed red pepper",0.5,"tsp",0.9,"cayenne")],[
 ("Cook the aromatics","Heat {0} in a medium pot over medium heat. Add {1} and cook until soft and lightly golden, 6–7 minutes. Add {2} and cook 1 minute.",420),
 ("Bloom the spices","Add {3}, {4}, {5} and {6}. Stir and cook 30–60 seconds.",60),
 ("Add lentils and liquid","Add {7}, {8} and {9}. Bring to a boil, then lower to a steady simmer. Add {10}.",0),
 ("Simmer","Cook uncovered, stirring occasionally, until the lentils break down into a thick soup, about 20 minutes. Add a splash of water if it gets too thick.",1200),
 ("Finish","Stir in {11}. Taste and adjust salt. Top each bowl with a spoonful of {12} and a pinch of {13}.",0)],
 notes="Red lentils only. Green or brown lentils hold their shape and will not thicken the soup.")

add("lemon-chicken-orzo-soup","Lemon Chicken Orzo Soup","soups",2,15,40,"pot",[
 I("olive oil",1,"tbsp",13.5,"olive_oil"),
 I("yellow onion, diced",0.5,"",55,"onion"),
 I("carrot, diced",1,"",60,"carrot"),
 I("celery stalk, diced",1,"",40,"celery"),
 I("garlic cloves, minced",2,"",6,"garlic"),
 I("low-sodium chicken broth",4,"cup",960,"chicken_broth"),
 I("boneless skinless chicken breast",0.5,"lb",227,"chicken_breast"),
 I("dry orzo",0.33,"cup",57,"orzo"),
 I("lemon juice",2,"tbsp",30,"lemon_juice"),
 I("fresh dill, chopped",1,"tbsp",1,"dill"),
 I("salt",0.5,"tsp",3,"salt"),
 I("black pepper",0.25,"tsp",0.6,"black_pepper")],[
 ("Soften the vegetables","Heat {0} in a medium pot over medium heat. Add {1}, {2} and {3}. Cook 6 minutes. Add {4} and cook 1 minute.",360),
 ("Poach the chicken","Add {5} and {6}. Bring to a simmer and cook until the chicken reaches 165°F, about 15 minutes.",900),
 ("Shred","Lift out the chicken and shred it with two forks.",0),
 ("Cook the orzo","Add {7} to the pot and simmer until tender, about 9 minutes.",540),
 ("Finish","Return the chicken. Stir in {8}, {9}, {10} and {11}.",0)])

add("lemon-garlic-hummus","Lemon Garlic Hummus with Crudités","appetizers",4,10,10,"olive",[
 I("tahini",0.25,"cup",60,"tahini"),
 I("lemon juice",3,"tbsp",45,"lemon_juice"),
 I("garlic clove",1,"",3,"garlic"),
 I("ground cumin",0.5,"tsp",1,"cumin"),
 I("salt",0.5,"tsp",3,"salt"),
 I("canned chickpeas, drained and rinsed",1,"can (15 oz)",240,"chickpeas"),
 I("olive oil",1,"tbsp",13.5,"olive_oil"),
 I("ice water",3,"tbsp",45,"water"),
 I("paprika",0.25,"tsp",0.6,"paprika"),
 I("carrots, cut into sticks",2,"",120,"carrot"),
 I("cucumber, cut into sticks",1,"",200,"cucumber")],[
 ("Whip the tahini","Blend {0} and {1} in a food processor for 1 minute.",60),
 ("Add the rest","Add {2}, {3}, {4}, {5} and {6}. Blend until a thick paste forms.",0),
 ("Loosen","With the machine running, add {7} a little at a time until smooth, 2–3 minutes.",180),
 ("Serve","Dust with {8}. Serve with {9} and {10}.",0)],
 notes="Keeps 5 days in the fridge.")

add("lemon-oregano-potatoes","Lemon Oregano Roasted Potatoes","sides",2,10,45,"leaf",[
 I("Yukon Gold potatoes, cut into 1-inch pieces",1,"lb",454,"potato"),
 I("olive oil",1.5,"tbsp",20,"olive_oil"),
 I("garlic cloves, smashed",3,"",9,"garlic"),
 I("dried oregano",1,"tsp",1,"oregano"),
 I("salt",0.5,"tsp",3,"salt"),
 I("black pepper",0.25,"tsp",0.6,"black_pepper"),
 I("lemon juice",1,"tbsp",15,"lemon_juice"),
 I("fresh parsley, chopped",1,"tbsp",4,"parsley")],[
 ("Heat the oven","Heat the oven to 425°F (220°C).",0),
 ("Season","Toss {0} with {1}, {2}, {3}, {4} and {5} on a baking sheet. Spread in one layer.",0),
 ("Roast","Roast 35–40 minutes, flipping halfway, until crisp and golden.",2250),
 ("Finish","Toss with {6} and {7}.",0)])

add("garlic-green-beans-almonds","Garlicky Green Beans with Almonds","sides",2,10,15,"leaf",[
 I("green beans, trimmed",8,"oz",227,"green_beans"),
 I("olive oil",1,"tbsp",13.5,"olive_oil"),
 I("garlic cloves, sliced",2,"",6,"garlic"),
 I("sliced almonds",2,"tbsp",14,"almonds"),
 I("salt",0.25,"tsp",1.5,"salt"),
 I("crushed red pepper",0.125,"tsp",0.2,"cayenne"),
 I("lemon juice",1,"tsp",5,"lemon_juice")],[
 ("Blanch","Boil {0} in salted water for 3 minutes. Drain.",180),
 ("Toast","Heat {1} in a skillet over medium heat. Add {3} and cook until golden, about 2 minutes. Add {2} and cook 30 seconds.",150),
 ("Finish","Add the beans, {4} and {5}. Toss 2 minutes. Stir in {6}.",120)])

add("honey-roasted-pears","Honey Roasted Pears with Yogurt & Walnuts","desserts",2,5,30,"pear",[
 I("ripe pears, halved and cored",2,"",356,"pear"),
 I("honey",1,"tbsp",21,"honey"),
 I("ground cinnamon",0.5,"tsp",1.3,"cinnamon"),
 I("walnuts, chopped",2,"tbsp",15,"walnuts"),
 I("plain Greek yogurt",0.5,"cup",120,"greek_yogurt")],[
 ("Heat the oven","Heat the oven to 400°F (200°C).",0),
 ("Roast","Place {0} cut side up in a baking dish. Brush with {1} and dust with {2}. Roast until tender, 20–25 minutes.",1380),
 ("Toast the walnuts","Add {3} to the dish for the last 5 minutes.",300),
 ("Serve","Serve the pears warm with {4} and the walnuts.",0)])

add("lemon-olive-oil-cake","Lemon Olive Oil Yogurt Cake","desserts",8,15,60,"lemon",[
 I("all-purpose flour",1.5,"cup",188,"flour"),
 I("baking powder",2,"tsp",9.2,"baking_powder"),
 I("salt",0.25,"tsp",1.5,"salt"),
 I("granulated sugar",0.75,"cup",150,"sugar"),
 I("zest of lemons",2,"",4,"lemon_juice"),
 I("large eggs",3,"",150,"egg"),
 I("plain Greek yogurt",0.5,"cup",120,"greek_yogurt"),
 I("olive oil",0.5,"cup",108,"olive_oil"),
 I("lemon juice",2,"tbsp",30,"lemon_juice")],[
 ("Heat the oven","Heat the oven to 350°F (180°C). Grease and line a 9-inch round pan or loaf pan.",0),
 ("Mix the dry ingredients","Whisk {0}, {1} and {2}.",0),
 ("Mix the wet ingredients","Rub {4} into {3}. Whisk in {5} until pale, then {6}, {7} and {8}.",0),
 ("Combine","Fold the dry ingredients into the wet until just combined. Pour into the pan.",0),
 ("Bake","Bake 40–45 minutes, until a toothpick comes out clean. Cool 15 minutes before removing from the pan.",2550)],
 notes="Keeps 4 days at room temperature, wrapped.")

add("shawarma-spice-blend","Shawarma Spice Blend","appendix",12,5,5,"jar",[
 I("ground cumin",1,"tbsp",6.3,"cumin"),
 I("ground coriander",1,"tbsp",5,"coriander"),
 I("paprika",1,"tbsp",6.9,"paprika"),
 I("turmeric",1,"tsp",3,"turmeric"),
 I("black pepper",1,"tsp",2.3,"black_pepper"),
 I("garlic powder",1,"tsp",3.1,"garlic_powder"),
 I("ground cinnamon",0.5,"tsp",1.3,"cinnamon"),
 I("cayenne pepper",0.25,"tsp",0.45,"cayenne")],[
 ("Mix","Stir together {0}, {1}, {2}, {3}, {4}, {5}, {6} and {7}.",0),
 ("Store","Keep in an airtight jar, away from heat and light, for up to 6 months.",0)],
 notes="Use about 2 teaspoons per pound of chicken, plus salt.", yu="tsp")

add("lemon-tahini-sauce","Lemon Tahini Sauce","appendix",4,5,5,"jar",[
 I("tahini",0.25,"cup",60,"tahini"),
 I("lemon juice",2,"tbsp",30,"lemon_juice"),
 I("garlic clove, grated",1,"",3,"garlic"),
 I("salt",0.25,"tsp",1.5,"salt"),
 I("cold water",3,"tbsp",45,"water")],[
 ("Mix","Whisk {0}, {1}, {2} and {3}. It will thicken and seize.",0),
 ("Thin","Whisk in {4} a tablespoon at a time until smooth and pourable.",0)],
 notes="Keeps 5 days in the fridge. Serving size is 2 tablespoons.")

add("tzatziki","Tzatziki","appendix",4,10,10,"bowl",[
 I("plain Greek yogurt",1,"cup",240,"greek_yogurt"),
 I("cucumber, grated and squeezed dry",0.5,"",150,"cucumber"),
 I("garlic clove, grated",1,"",3,"garlic"),
 I("fresh dill, chopped",2,"tbsp",2,"dill"),
 I("lemon juice",1,"tbsp",15,"lemon_juice"),
 I("olive oil",1,"tsp",4.5,"olive_oil"),
 I("salt",0.25,"tsp",1.5,"salt")],[
 ("Mix","Stir together {0}, {1}, {2}, {3}, {4}, {5} and {6}.",0),
 ("Chill","Refrigerate at least 30 minutes.",1800)],
 notes="Keeps 4 days in the fridge.")

add("apple-cider-spice-muffins","Apple Cider Spice Muffins","desserts",12,40,70,"muffin",[
 I("fresh apple cider (not hard cider or apple cider vinegar)",0.75,"cup",180,"apple_cider"),
 I("all-purpose flour",1.75,"cup",219,"flour"),
 I("baking powder",1,"tsp",4.6,"baking_powder"),
 I("baking soda",0.5,"tsp",2.3,"baking_soda"),
 I("salt",0.75,"tsp",4.5,"salt"),
 I("ground cinnamon",2,"tsp",5.2,"cinnamon"),
 I("ground allspice",0.25,"tsp",0.5,"allspice"),
 I("ground cloves",0.25,"tsp",0.5,"cloves"),
 I("ground nutmeg",0.25,"tsp",0.55,"nutmeg"),
 I("vegetable oil or melted coconut oil",0.5,"cup",113,"veg_oil"),
 I("light or dark brown sugar",0.5,"cup",100,"brown_sugar"),
 I("granulated sugar",0.5,"cup",100,"sugar"),
 I("large eggs, room temperature",2,"",100,"egg"),
 I("unsweetened applesauce",0.25,"cup",60,"applesauce"),
 I("peeled and shredded apple (about 1½–2 apples)",1.5,"cup",210,"apple"),
 I("chopped walnuts (optional)",0.75,"cup",90,"walnuts",opt=True),
 I("granulated sugar, for the topping",0.5,"cup",100,"sugar"),
 I("ground cinnamon, for the topping",1.5,"tsp",3.9,"cinnamon"),
 I("unsalted butter, melted, for the topping",2,"tbsp",28,"butter")],[
 ("Reduce the cider","Simmer {0} in a small saucepan over medium heat, stirring now and then, until it reduces to about a third of its volume (¼ cup for a full batch), about 20 minutes. It will darken but not thicken much. Pour into a heat-safe cup and cool to room temperature. The fridge speeds this up.",1200),
 ("Heat the oven","Heat the oven to 425°F (220°C). Grease a muffin pan or line it with liners.",0),
 ("Mix the dry ingredients","In a large bowl, whisk {1}, {2}, {3}, {4}, {5}, {6}, {7} and {8}.",0),
 ("Mix the wet ingredients","In a medium bowl, whisk {9}, {10}, {11}, {12}, {13} and the cooled cider. Pour into the dry ingredients and whisk until just combined. Fold in {14} and {15}.",0),
 ("Fill the pan","Divide the batter between the cups, filling each one to the top.",0),
 ("Bake hot","Bake 5 minutes at 425°F.",300),
 ("Lower the heat","Without opening the oven, lower it to 350°F (175°C). Bake 15–16 minutes more, until a toothpick in the center comes out clean.",930),
 ("Cool","Cool in the pan on a rack for 10 minutes, then move the muffins to the rack.",600),
 ("Add the topping","Mix {16} and {17} in a bowl. Brush the top of each warm muffin with {18}, then dip it in the cinnamon sugar. For a full coat, peel off the liner and roll the whole muffin.",0)],
 notes="Use fresh apple cider from the refrigerated produce section, not hard cider or apple cider vinegar. No applesauce: use mashed banana, sour cream or plain yogurt. Mini muffins: makes about 30; bake at 350°F the whole time for 11–13 minutes. The reduced cider keeps 3 days in the fridge. Muffins keep 3 days at room temperature or 1 week in the fridge, and freeze for 3 months. The coating gets sticky by day 2. Nutrition does not include the optional walnuts.",
 yu="muffins",src="Sally's Baking Addiction",med=False,url="https://sallysbakingaddiction.com/apple-cider-spice-muffins/",default=12)

add("maple-bacon-doughnuts","Homemade Maple Bacon Doughnuts","desserts",12,50,130,"donut",[
 I("whole milk, warmed to about 110°F (43°C)",1,"cup",244,"milk"),
 I("active dry yeast",1,"tbsp",9,"yeast"),
 I("granulated sugar",0.33,"cup",65,"sugar"),
 I("large eggs",2,"",100,"egg"),
 I("unsalted butter, melted and slightly cooled",6,"tbsp",85,"butter"),
 I("pure vanilla extract",1,"tsp",4.2,"vanilla"),
 I("ground nutmeg",0.25,"tsp",0.55,"nutmeg"),
 I("salt",0.5,"tsp",3,"salt"),
 I("all-purpose flour, plus more as needed",4,"cup",500,"flour"),
 I("vegetable oil, for frying (1–2 quarts, enough to fill your pot about ⅓ deep)",None,"",120,"veg_oil"),
 I("unsalted butter, for the icing",3,"tbsp",43,"butter"),
 I("pure maple syrup",0.5,"cup",160,"maple_syrup"),
 I("confectioners' sugar, sifted",1.75,"cup",195,"sugar"),
 I("salt, for the icing",0.125,"tsp",0.75,"salt"),
 I("maple extract (optional)",0.25,"tsp",1,"vanilla",opt=True),
 I("slices cooked bacon, cut in half",12,"",96,"bacon")],[
 ("Proof the yeast","In the bowl of a stand mixer, whisk {0}, {1} and {2}. Cover and let sit 5 minutes. It should be a little foamy on top. If it isn't, start again with fresh yeast.",300),
 ("Make the dough","Add {3}, {4}, {5}, {6}, {7} and half of the {8}. Beat on low for 1 minute, scraping down the bowl. Add the rest of the flour and beat on medium until the dough pulls away from the sides, about 2 minutes. If it doesn't, add more flour 1 tablespoon at a time. The dough should stay slightly sticky. Without a mixer, use a wooden spoon or sturdy spatula.",120),
 ("Knead","Beat 5–7 minutes more with the dough hook, or knead by hand on a lightly floured surface. If it gets too sticky, add flour 1 teaspoon at a time. It's ready when a poke slowly springs back, or when a small piece stretches thin enough to see light through without tearing.",420),
 ("Rise","Put the dough in a lightly greased large bowl and turn to coat. Cover and leave somewhere warm until doubled, 1½–2 hours.",5400),
 ("Shape","Punch down the dough and turn it out onto a lightly floured surface. Roll to ½ inch thick. Cut with a 3–3½ inch doughnut cutter, or a large and a small round cutter. Re-roll the scraps as needed.",0),
 ("Rest","Set the doughnuts and holes on 1–2 baking sheets lined with parchment or silicone mats. Cover loosely and let them rest while the oil heats. Set a cooling rack over another baking sheet.",0),
 ("Fry","Heat {9} in a large heavy pot over medium heat to 375°F (190°C). Fry 2–3 doughnuts at a time, about 1 minute per side. Fry the holes about 30 seconds per side. Lift out with a metal slotted spoon onto the rack. Turn off the heat when done.",60),
 ("Make the icing","Melt {10} and {11} in a small saucepan over low heat, whisking now and then. Take off the heat and whisk in {12}, {13} and {14}.",0),
 ("Ice and top","Dip each warm doughnut into the icing and set it back on the rack. The icing thickens quickly, so rewarm it over low heat as needed. Press {15} on top, or crumble it over. The icing sets in about 30 minutes.",1800)],
 notes="Best the same day. Keeps 1–2 days in an airtight container at room temperature or in the fridge. Overnight: after kneading, refrigerate the covered dough 8–12 hours, then let it finish rising somewhere warm until doubled before shaping. Freezing: freeze shaped, unfried doughnuts up to 3 months, thaw at room temperature 4–5 hours, then fry. Or freeze fried, un-iced doughnuts up to 3 months, reheat, then ice. Whole milk or buttermilk make the most tender dough. Instant yeast rises a little faster. Let used oil cool, then bin it or reuse it. Don't pour it down the drain. Nutrition is per doughnut with its hole, assumes about 10 g of frying oil absorbed per doughnut, and leaves out the optional maple extract.",
 yu="doughnuts",src="Sally's Baking Addiction",med=False,url="https://sallysbakingaddiction.com/homemade-maple-bacon-doughnuts/",default=12)

add("healthy-berry-streusel-bars","Healthy Berry Streusel Bars","desserts",12,35,180,"bars",[
 I("cornstarch",1.5,"tbsp",12,"cornstarch"),
 I("water",1.5,"tbsp",23,"water"),
 I("fresh or frozen mixed berries (don't thaw)",2,"cup",300,"mixed_berries"),
 I("pure maple syrup, for the filling",0.25,"cup",80,"maple_syrup"),
 I("coconut sugar, brown sugar or granulated sugar",1,"tbsp",11,"brown_sugar"),
 I("old-fashioned rolled oats or quick oats",2.5,"cup",213,"oats"),
 I("ground cinnamon",0.5,"tsp",1.3,"cinnamon"),
 I("salt",1,"pinch",0.4,"salt"),
 I("almond butter",1,"cup",255,"almond_butter"),
 I("pure maple syrup, for the crust",0.25,"cup",80,"maple_syrup"),
 I("unsweetened applesauce",0.25,"cup",60,"applesauce"),
 I("coconut oil, melted (or melted butter)",0.25,"cup",56,"coconut_oil"),
 I("sliced or chopped almonds, for the topping",0.5,"cup",64,"almonds"),
 I("rolled oats, for the topping",1,"tbsp",5,"oats")],[
 ("Make the filling","Stir {0} and {1} until the cornstarch dissolves. In a medium saucepan over medium heat, combine the cornstarch mixture, {2}, {3} and {4}. Stir with a rubber spatula, pressing some of the berries against the pan to break them up. Bring to a simmer and cook 2 minutes, stirring constantly.",120),
 ("Cool the filling","Take off the heat and cool completely. It thickens as it cools. After 30 minutes at room temperature it can go in the fridge to finish. It can be cold or room temperature when you use it, but not warm.",1800),
 ("Heat the oven","Heat the oven to 350°F (175°C). Line an 8- or 9-inch square pan with parchment, leaving an overhang on two sides for lifting the bars out.",0),
 ("Make the crust and streusel","Pulse {5} in a food processor or blender until slightly broken up, about 10 pulses for rolled oats or 5–6 for quick oats. Tip into a bowl and stir in {6}, {7}, {8}, {9}, {10} and {11}. The mixture will be thick and wet.",0),
 ("Press the crust","Press about ¾ of the oat mixture firmly and evenly into the pan with a flat spatula or the back of a spoon. Spread the cooled filling evenly over it.",0),
 ("Add the topping","Mix {12} into the remaining oat mixture and scatter it over the filling. Sprinkle {13} on top.",0),
 ("Bake","Bake 27–31 minutes, until the topping is lightly browned.",1740),
 ("Cool and cut","Cool in the pan on a rack. After about 1 hour, move the pan to the fridge to finish cooling. Lift the bars out by the parchment and cut into squares.",3600)],
 notes="Keep covered in the fridge up to 1 week. Freeze cut bars between sheets of parchment up to 3 months; thaw in the fridge or at room temperature. Any berry mix works (1 cup blueberries, ½ cup chopped strawberries and ½ cup raspberries is one option), or chopped cherries. Peanut, cashew or sunflower seed butter can replace the almond butter. Any chopped nut, sunflower seeds or pepitas can replace the almonds. With no nuts, add ¼ cup (20 g) oats to the topping instead and skip the extra tablespoon of oats. Use certified gluten-free oats for gluten-free bars.",
 yu="bars",src="Sally's Baking Addiction",med=False,url="https://sallysbakingaddiction.com/healthy-berry-streusel-bars/",default=12)

add("baked-maple-doughnuts","Baked Maple Doughnuts","desserts",6,15,40,"donut",[
 I("all-purpose flour",1,"cup",125,"flour"),
 I("baking powder",0.75,"tsp",3.4,"baking_powder"),
 I("baking soda",0.25,"tsp",1.2,"baking_soda"),
 I("salt",0.25,"tsp",1.5,"salt"),
 I("ground nutmeg",0.25,"tsp",0.55,"nutmeg"),
 I("ground cinnamon",0.25,"tsp",0.65,"cinnamon"),
 I("large egg",1,"",50,"egg"),
 I("whole milk",0.33,"cup",81,"milk"),
 I("pure maple syrup, for the batter",0.25,"cup",80,"maple_syrup"),
 I("brown sugar or coconut sugar",2,"tbsp",25,"brown_sugar"),
 I("unsalted butter, melted, for the batter",3,"tbsp",43,"butter"),
 I("pure vanilla extract",1,"tsp",4.2,"vanilla"),
 I("confectioners' sugar, for the glaze",0.75,"cup",90,"sugar"),
 I("pure maple syrup, for the glaze",3,"tbsp",60,"maple_syrup"),
 I("unsalted butter, melted, for the glaze",1,"tbsp",14,"butter"),
 I("salt, for the glaze",1,"pinch",0.4,"salt")],[
 ("Heat the oven","Heat the oven to 350°F (175°C). Grease a 6-cavity doughnut pan well with butter.",0),
 ("Mix the dry ingredients","Whisk {0}, {1}, {2}, {3}, {4} and {5} in a large bowl.",0),
 ("Mix the wet ingredients","In another bowl, whisk {6}, {7}, {8}, {9}, {10} and {11}. Pour into the dry ingredients and stir until just combined.",0),
 ("Fill the pan","Spoon the batter into the cavities, filling each about ¾ full.",0),
 ("Bake","Bake 10–12 minutes, until the tops spring back when pressed.",660),
 ("Cool","Cool in the pan 5 minutes, then turn out onto a rack and cool 10 minutes more.",300),
 ("Glaze","Whisk {12}, {13}, {14} and {15} until smooth. Dip the top of each doughnut in the glaze and set on the rack until it sets, about 15 minutes.",900)],
 notes="No doughnut pan: bake in a greased muffin tin as doughnut muffins, 14–18 minutes for regular cups or about 20 minutes for jumbo cups. Best the same day. Keeps 2 days covered at room temperature.",
 yu="doughnuts",med=False,default=6)

add("fig-date-tahini-smoothie","Fig, Date & Tahini Smoothie","drinks",1,5,15,"glass",[
 I("frozen banana",1,"",118,"banana"),
 I("dried figs, stems removed",3,"",45,"dried_figs"),
 I("Medjool date, pitted",1,"",24,"dates"),
 I("plain Greek yogurt",0.33,"cup",80,"greek_yogurt"),
 I("tahini",1,"tbsp",15,"tahini"),
 I("milk",0.75,"cup",183,"milk"),
 I("ground cinnamon",0.25,"tsp",0.65,"cinnamon"),
 I("ice cubes",4,"",100,"water")],[
 ("Soften the fruit","If {1} and {2} are firm, soak them in hot water for 10 minutes, then drain.",600),
 ("Blend","Blend {0}, the figs and date, {3}, {4}, {5}, {6} and {7} until smooth, about 1 minute. Add a splash more milk if it's too thick.",60)],
 notes="Best fresh. Freeze ripe bananas peeled and broken in half.",
 med=True,default=1)

add("pomegranate-berry-smoothie","Pomegranate Berry Smoothie","drinks",1,5,5,"glass",[
 I("frozen mixed berries",1,"cup",150,"mixed_berries"),
 I("100% pomegranate juice",0.5,"cup",125,"pomegranate_juice"),
 I("plain Greek yogurt",0.5,"cup",120,"greek_yogurt"),
 I("frozen banana",0.5,"",59,"banana"),
 I("honey (optional)",1,"tsp",7,"honey",opt=True)],[
 ("Blend","Blend {0}, {1}, {2}, {3} and {4} until smooth, about 1 minute. Add a splash of water or more juice if it's too thick.",60)],
 notes="Best fresh. Nutrition does not include the optional honey.",
 med=True,default=1)

add("orange-date-smoothie","Orange, Date & Vanilla Smoothie","drinks",1,5,5,"glass",[
 I("large orange, peeled and seeded",1,"",180,"orange"),
 I("Medjool dates, pitted",2,"",48,"dates"),
 I("plain Greek yogurt",0.5,"cup",120,"greek_yogurt"),
 I("milk",0.5,"cup",122,"milk"),
 I("pure vanilla extract",0.5,"tsp",2.1,"vanilla"),
 I("ice cubes",4,"",100,"water")],[
 ("Blend","Blend {0}, {1}, {2}, {3}, {4} and {5} until smooth, about 1 minute.",60)],
 notes="Best fresh. Soak the dates in hot water for 10 minutes first if they're firm.",
 med=True,default=1)

add("sesame-ginger-stir-fry","Sesame Ginger Stir-Fry over Rice","entrees",2,15,30,"bowl",[
 I("frozen broccoli stir-fry vegetable blend",1,"lb",454,"stirfry_veg"),
 I("cooked white or brown rice",2,"cup",316,"rice_cooked"),
 I("soy sauce",3,"tbsp",48,"soy_sauce"),
 I("toasted sesame oil",1,"tbsp",13.6,"sesame_oil"),
 I("chili garlic sauce",1.5,"tsp",9,"chili_garlic"),
 I("honey",1,"tbsp",21,"honey"),
 I("ground ginger",0.5,"tsp",0.9,"ginger_ground"),
 I("cornstarch",1,"tbsp",8,"cornstarch"),
 I("water",3,"tbsp",45,"water"),
 I("garlic cloves, minced",3,"",9,"garlic"),
 I("sesame seeds",1,"tsp",3,"sesame_seeds"),
 I("olive oil or other cooking oil",1,"tbsp",13.5,"olive_oil"),
 I("large eggs",2,"",100,"egg")],[
 ("Cook the rice","Start the rice first, enough for {1}, since it takes the longest.",1200),
 ("Mix the sauce","Whisk {2}, {3}, {4}, {5}, {6}, {7} and {8} in a small bowl until the cornstarch dissolves.",0),
 ("Stir-fry the vegetables","Heat {11} in a large pan or wok over high heat until shimmering. Add {0} straight from frozen. Stir-fry 4–5 minutes, until most of the moisture has cooked off and the edges start to brown. Add {9} and cook 1 minute.",300),
 ("Scramble the eggs","Push the vegetables to one side. Crack {12} into the empty side and scramble until just set, then mix them into the vegetables.",0),
 ("Add the sauce","Stir the sauce, pour it over everything and toss to coat. It thickens in 30–60 seconds. Take off the heat.",60),
 ("Serve","Serve over the rice and top with {10}. Add more chili garlic sauce for more heat.",0)],
 notes="Fresh ginger works instead of ground: use about 1 teaspoon, grated. Keeps 3 days in the fridge.",
 med=False)

add("crispy-chickpea-carrot-bowl","Crispy Chickpea & Roasted Carrot Bowl with Tahini-Lemon Dressing","entrees",2,20,45,"bowl",[
 I("canned chickpeas, drained, rinsed and patted dry",1,"can (15 oz)",240,"chickpeas"),
 I("carrots, cut into coins or sticks",3,"",180,"carrot"),
 I("dry quinoa",0.75,"cup",128,"quinoa"),
 I("water, for the quinoa",1.5,"cup",355,"water"),
 I("olive oil",3,"tbsp",40,"olive_oil"),
 I("paprika",1,"tsp",2.3,"paprika"),
 I("ground cumin",0.75,"tsp",1.6,"cumin"),
 I("turmeric",0.25,"tsp",0.75,"turmeric"),
 I("garlic powder",0.5,"tsp",1.5,"garlic_powder"),
 I("coarse sea salt",0.75,"tsp",3.6,"salt"),
 I("tahini",3,"tbsp",45,"tahini"),
 I("lemon juice",2,"tbsp",30,"lemon_juice"),
 I("water, for the dressing",2,"tbsp",30,"water"),
 I("garlic clove, grated",1,"",3,"garlic"),
 I("kalamata olives",0.25,"cup",35,"olives"),
 I("fresh parsley, chopped",2,"tbsp",8,"parsley"),
 I("honey",0.5,"tsp",3.5,"honey")],[
 ("Heat the oven","Heat the oven to 425°F (220°C). Spread {0} on a clean towel and pat completely dry.",0),
 ("Season and roast","Toss the chickpeas and {1} with {4}, {5}, {6}, {7}, {8} and {9}. Spread in a single layer on a sheet pan, chickpeas on one side and carrots on the other. Roast 25–30 minutes, shaking the pan halfway, until the chickpeas are golden and crisp and the carrots are caramelized.",1800),
 ("Cook the quinoa","Rinse {2}. Bring to a boil with {3}, then cover and cook on low 15 minutes, until the water is absorbed. Fluff with a fork.",900),
 ("Make the dressing","Whisk {10}, {11}, {12}, {13} and {16} until smooth. Add a little more water if it's too thick to pour. Season with salt.",0),
 ("Assemble","Divide the quinoa between two bowls. Top with the chickpeas, carrots and {14}. Drizzle with the dressing and scatter {15} over the top.",0)],
 notes="Keeps 3 days in the fridge. Store the dressing separately. The chickpeas soften once stored.")

add("lentil-grain-bowl-yogurt-peppers","Mediterranean Lentil Bowl with Herby Yogurt & Roasted Peppers","entrees",2,20,40,"bowl",[
 I("green or brown lentils (dry)",0.75,"cup",144,"lentils"),
 I("water, for the lentils",2,"cup",473,"water"),
 I("frozen pepper and onion blend",2,"cup",230,"pepper_onion"),
 I("olive oil, divided",3,"tbsp",40,"olive_oil"),
 I("ground cumin",1,"tsp",2.1,"cumin"),
 I("paprika",0.75,"tsp",1.7,"paprika"),
 I("turmeric",0.25,"tsp",0.75,"turmeric"),
 I("garlic powder",0.5,"tsp",1.5,"garlic_powder"),
 I("red wine vinegar",1,"tsp",5,"vinegar"),
 I("coarse sea salt, divided",1,"tsp",4.8,"salt"),
 I("plain yogurt",0.5,"cup",122,"yogurt"),
 I("garlic clove, grated",1,"",3,"garlic"),
 I("lemon juice",1.5,"tbsp",22,"lemon_juice"),
 I("dried oregano",0.5,"tsp",0.5,"oregano"),
 I("kalamata olives",0.25,"cup",35,"olives"),
 I("pepitas",3,"tbsp",24,"pepitas"),
 I("walnuts, roughly chopped",3,"tbsp",22,"walnuts"),
 I("crushed red pepper",0.25,"tsp",0.5,"cayenne",opt=True)],[
 ("Cook the lentils","Rinse {0} and add to a pot with {1}. Bring to a boil, then simmer uncovered 20–25 minutes, until tender but not mushy. Drain any excess water. Stir in half the olive oil, {4}, {5}, {6}, {7}, {8} and most of the salt. Taste and adjust.",1500),
 ("Roast the peppers and onions","While the lentils cook, heat the oven to 425°F (220°C). Spread {2} straight from frozen on a sheet pan in a single layer. Toss with the remaining olive oil and a pinch of salt. Roast 20–25 minutes, until the edges are charred and most of the moisture is gone.",1500),
 ("Toast the nuts and seeds","Toast {15} and {16} in a dry pan over medium heat for 3–4 minutes, stirring constantly, until golden. Remove from the heat right away.",240),
 ("Make the yogurt sauce","Stir together {10}, {11}, {12}, {13} and a pinch of salt. Thin with a splash of water if needed.",0),
 ("Assemble","Divide the lentils between two bowls. Top with the peppers and onions, {14} and the toasted nuts and seeds. Spoon the yogurt sauce over the top and finish with {17}.",0)],
 notes="Can be served over rice or quinoa.")

add("spaghetti-alla-nerano","Spaghetti alla Nerano","entrees",4,15,30,"bowl",[
 I("extra-virgin olive oil, for frying",0.5,"cup",108,"olive_oil",ng=35),
 I("extra-virgin olive oil",3,"tbsp",40,"olive_oil"),
 I("zucchini, sliced thin",1.5,"lb",680,"zucchini"),
 I("salt and pepper, to taste",None,"",3,"salt"),
 I("spaghetti",14,"oz",397,"spaghetti"),
 I("garlic cloves",2,"",6,"garlic"),
 I("provolone cheese, grated",7,"oz",198,"provolone"),
 I("Parmesan cheese, grated",2,"oz",57,"parmesan"),
 I("fresh basil leaves",20,"",10,"basil"),
 I("pasta cooking water, reserved",1.5,"cup",355,"water")],[
 ("Fry the zucchini","Heat {0} in a large, deep skillet to 350°F. Fry {2} until it starts to brown, turning as needed. Drain on a paper towel-lined plate and season with salt.",600),
 ("Cook the pasta","Bring a large saucepan of water to a boil and salt it. Return to a full boil, add {4} and cook until very al dente. Save {9}, then drain.",540),
 ("Make the garlic oil","Warm {1} in a large skillet over medium heat. Cook {5} for 2 minutes, then remove the garlic.",120),
 ("Add the cheese","Add the pasta to the garlic oil and toss. Add some of the pasta water, {6} and {7}, and toss until combined and the pasta is al dente.",0),
 ("Finish","Add the fried zucchini, half of {8} and more pasta water if needed. Toss gently. Stir in the remaining basil and season with black pepper.",0)],
 src="The Encyclopedia of Mediterranean",page=95)

add("chicken-tagine-couscous","Chicken Tagine with Warm Couscous Salad","entrees",6,25,40,"pot",[
 I("extra-virgin olive oil",2,"tbsp",27,"olive_oil"),
 I("bone-in, skin-on chicken drumsticks or thighs",8,"",1360,"chicken_skin_on",ng=900),
 I("salt and pepper, to taste",None,"",3,"salt"),
 I("onion, minced",1,"",110,"onion"),
 I("garlic cloves, minced",4,"",12,"garlic"),
 I("grated fresh ginger",1,"tsp",2,"ginger_fresh"),
 I("lemon, zested",1,"",2,"lemon_zest"),
 I("paprika",1,"tsp",2.3,"paprika"),
 I("cumin",0.5,"tsp",1.05,"cumin"),
 I("cayenne pepper",0.125,"tsp",0.2,"cayenne"),
 I("coriander",0.5,"tsp",0.9,"coriander"),
 I("cinnamon",0.25,"tsp",0.65,"cinnamon"),
 I("chicken stock, for deglazing",0.5,"cup",120,"chicken_broth"),
 I("chicken stock",2,"cup",480,"chicken_broth"),
 I("carrot, peeled and cut into thin half-moons",1,"",60,"carrot"),
 I("honey",1,"tbsp",21,"honey"),
 I("halved dried apricots",0.75,"cup",98,"dried_apricots"),
 I("chickpeas, drained and rinsed",1,"can (14 oz)",240,"chickpeas"),
 I("fresh mint, chopped, for garnish",None,"",3,"mint"),
 I("Warm Couscous Salad (p. 377), for serving",None,"",0,"water",opt=True)],[
 ("Brown the chicken","Warm {0} in a Dutch oven over medium-high heat. Season {1} with salt and pepper, add to the pot and cook, stirring occasionally, until browned, about 6 minutes. Remove and set aside.",360),
 ("Soften the onion","Lower the heat to medium. Add {3} and cook, stirring occasionally, until softened, about 5 minutes. Add {4}, {5}, {6}, {7}, {8}, {9}, {10} and {11} and cook, stirring constantly, for 1 minute.",300),
 ("Deglaze","Pour in {12} and simmer for 3 minutes, scraping up the browned bits from the bottom of the pot.",180),
 ("Simmer","Add {13}, {14}, {15} and {16} and bring to a simmer. Nestle the chicken into the pot and cook until it reaches 165°F inside, about 10 minutes.",600),
 ("Add the chickpeas","Add {17}, cover and cook until heated through, about 5 minutes.",300),
 ("Serve","Garnish with {18} and serve over the couscous salad.",0)],
 notes="Made without wine: the book uses ½ cup white wine in step 3. Warm Couscous Salad: p. 377. Homemade chicken stock: p. 482.",
 src="The Encyclopedia of Mediterranean",page=130)

add("garlic-lime-calamari","Garlic & Lime Calamari","entrees",4,10,20,"fish",[
 I("squid, cleaned (see p. 199) and sliced into rings",1.5,"lb",680,"squid"),
 I("extra-virgin olive oil",2,"tbsp",27,"olive_oil"),
 I("unsalted butter",1,"tbsp",14,"butter"),
 I("garlic cloves, chopped",10,"",30,"garlic"),
 I("vegetable stock",3,"tbsp",45,"veg_broth"),
 I("limes, juiced",1.5,"",45,"lime_juice"),
 I("salt and pepper, to taste",None,"",2,"salt"),
 I("pinch of cayenne pepper",None,"",0.2,"cayenne"),
 I("chopped fresh dill",3,"tbsp",2,"dill")],[
 ("Make the garlic butter","Pat {0} dry and set aside. Warm {1} and {2} in a large cast-iron skillet over medium-high heat. When the butter starts to foam, add {3} and cook, stirring constantly, until fragrant, about 1 minute.",60),
 ("Cook the squid","Add the squid and cook for 2 minutes. Stir in {4} and {5} and cook 30 seconds more, until warmed through. Remove from the heat.",150),
 ("Finish","Season with salt and pepper and stir in the {7} and {8}.",0)],
 notes="Made without wine: the book uses 3 tablespoons white wine in step 2. Cleaning squid: p. 199.",
 src="The Encyclopedia of Mediterranean",page=132)

add("spinach-fennel-apple-trout","Spinach, Fennel & Apple Salad with Smoked Trout","entrees",4,15,30,"leaf",[
 I("white wine vinegar",2,"tbsp",30,"white_wine_vinegar"),
 I("fresh lemon juice",1,"tbsp",15,"lemon_juice"),
 I("whole-grain mustard",1,"tbsp",15,"mustard"),
 I("honey",1,"tsp",7,"honey"),
 I("extra-virgin olive oil",0.5,"cup",108,"olive_oil"),
 I("shallot, minced",1,"",40,"shallot"),
 I("chopped fresh tarragon",2,"tsp",1,"tarragon"),
 I("salt and pepper, to taste",None,"",2,"salt"),
 I("baby spinach",4,"cup",120,"spinach"),
 I("Granny Smith apples, halved, cores removed, sliced thin",2,"",360,"apple"),
 I("fennel bulb, trimmed, core removed, and sliced thin",1,"",230,"fennel"),
 I("smoked trout, skin removed, flaked",0.5,"lb",227,"smoked_trout")],[
 ("Start the vinaigrette","Whisk {0}, {1}, {2} and {3} in a salad bowl.",0),
 ("Finish the vinaigrette","Slowly drizzle in {4}, whisking constantly, until emulsified. Stir in {5} and {6} and season with salt and pepper.",0),
 ("Toss","Add {8}, {9} and {10} to the bowl and toss to coat.",0),
 ("Serve","Plate the salad and top each portion with some of {11}.",0)],
 src="The Encyclopedia of Mediterranean",page=168)

add("coconut-curry-lentils-rice","Coconut Curry Lentils with Rice","entrees",2,20,45,"pot",[
 I("red lentils (dry)",0.75,"cup",144,"red_lentils"),
 I("full-fat coconut milk",0.67,"cup",151,"coconut_milk"),
 I("water or vegetable broth",1.75,"cup",414,"veg_broth"),
 I("frozen bell pepper and onion blend",1.5,"cup",170,"pepper_onion"),
 I("carrots, diced",2,"",120,"carrot"),
 I("olive oil or coconut oil",1,"tbsp",13.5,"olive_oil"),
 I("curry powder",1.5,"tsp",3,"curry_powder"),
 I("ground cumin",0.5,"tsp",1.05,"cumin"),
 I("turmeric",0.25,"tsp",0.75,"turmeric"),
 I("garlic powder",0.5,"tsp",1.5,"garlic_powder"),
 I("coarse sea salt",0.75,"tsp",3.6,"salt"),
 I("white or brown rice (dry)",0.5,"cup",93,"rice_dry"),
 I("water, for the rice",1,"cup",237,"water"),
 I("garlic cloves, minced",3,"",9,"garlic")],[
 ("Cook the rice","Rinse {11} and add to a pot with {12}. Bring to a boil, then cover, lower the heat and cook 18 minutes. Set aside.",1080),
 ("Soften the vegetables","Heat {5} in a medium pot over medium heat. Cook {4} for 5 minutes, until starting to soften. Add {3} straight from frozen and cook 3–4 minutes more, until most of the moisture is gone.",540),
 ("Add the spices","Add {13}, {6}, {7}, {8} and {9}. Stir and cook for 1 minute.",60),
 ("Simmer","Add {0}, {1} and {2}. Bring to a gentle boil, lower to a simmer and season with {10}. Cook uncovered 20–22 minutes, stirring occasionally, until the lentils break down and the curry is thick. Add a splash of water if it gets too thick.",1320),
 ("Serve","Serve over the rice.",0)],
 notes="Freezing: cool completely and portion into flat freezer bags. Freeze the rice separately.")

add("green-lentil-carrot-quinoa-bowl","Green Lentil & Carrot Quinoa Bowl with Yogurt Sauce","entrees",2,20,40,"bowl",[
 I("green lentils (dry)",0.75,"cup",144,"lentils"),
 I("water, for the lentils",2,"cup",473,"water"),
 I("quinoa (dry)",0.5,"cup",85,"quinoa"),
 I("water, for the quinoa",1,"cup",237,"water"),
 I("carrots, cut into coins",3,"",180,"carrot"),
 I("olive oil, divided",2,"tbsp",27,"olive_oil"),
 I("ground cumin",1,"tsp",2.1,"cumin"),
 I("paprika",0.75,"tsp",1.7,"paprika"),
 I("garlic powder",0.5,"tsp",1.5,"garlic_powder"),
 I("coarse sea salt, divided",0.75,"tsp",3.6,"salt"),
 I("plain yogurt",0.5,"cup",122,"yogurt"),
 I("garlic clove, grated",1,"",3,"garlic"),
 I("dried oregano",0.5,"tsp",0.5,"oregano"),
 I("olive oil, for the sauce",1,"tsp",4.5,"olive_oil"),
 I("green olives",0.25,"cup",34,"green_olives"),
 I("pepitas or walnuts",3,"tbsp",24,"pepitas")],[
 ("Cook the lentils","Rinse {0} and add to a pot with {1}. Bring to a boil, then simmer uncovered 20–25 minutes, until tender but holding their shape. Drain and toss with a little of the olive oil and a pinch of the salt.",1500),
 ("Roast the carrots","Heat the oven to 425°F. Toss {4} with the rest of the olive oil, {6}, {7}, {8} and the rest of the salt. Spread on a sheet pan and roast 25 minutes, until caramelised and tender.",1500),
 ("Cook the quinoa","Rinse {2} and add to a pot with {3}. Bring to a boil, then cover, lower the heat and cook 15 minutes. Fluff with a fork.",900),
 ("Toast the nuts","Toast {15} in a dry pan over medium heat for 3–4 minutes, until golden.",240),
 ("Make the yogurt sauce","Stir together {10}, {11}, {12}, {13} and a pinch of salt. Thin with a splash of water if needed.",0),
 ("Assemble","Divide the quinoa between bowls and top with the lentils, carrots, {14} and the toasted nuts. Spoon the yogurt sauce over.",0)],
 notes="Freezing: freeze the quinoa and lentils together and the carrots separately. Make the yogurt sauce fresh.")

add("corn-broccoli-fried-rice","Corn & Broccoli Fried Rice with Egg","entrees",2,15,20,"bowl",[
 I("white rice, cooked and cooled (about ½ cup dry)",1.5,"cup",237,"rice_cooked"),
 I("frozen broccoli, roughly chopped if large",1.5,"cup",140,"broccoli_frozen"),
 I("frozen corn",0.75,"cup",100,"corn_frozen"),
 I("eggs",3,"",150,"egg"),
 I("soy sauce",3,"tbsp",48,"soy_sauce"),
 I("toasted sesame oil",1,"tbsp",13.6,"sesame_oil"),
 I("coconut oil or olive oil",2,"tbsp",27,"coconut_oil"),
 I("garlic powder",0.5,"tsp",1.5,"garlic_powder"),
 I("ground ginger",0.25,"tsp",0.45,"ginger_ground"),
 I("sesame seeds, for garnish",1,"tsp",3,"sesame_seeds"),
 I("garlic cloves, minced",2,"",6,"garlic")],[
 ("Prep the rice","Use day-old rice if you have it. If the rice is freshly cooked, spread it on a tray and let it cool completely first.",0),
 ("Cook the vegetables","Heat {6} in a large pan or wok over high heat. Add {1} and {2} straight from frozen and stir-fry 4–5 minutes, until the moisture cooks off and the edges colour. Add {10}, {7} and {8} and cook 1 minute more.",360),
 ("Scramble the eggs","Push the vegetables to one side. Crack {3} into the empty side and scramble until just set, then mix into the vegetables.",0),
 ("Add the rice","Add {0} and toss over high heat. Pour over {4} and {5} and stir-fry 2 minutes more, until coated and crisp in spots.",120),
 ("Serve","Top with {9}.",0)],
 notes="Freezing: cool completely and portion into flat freezer bags. Reheat in a pan over medium heat with a splash of water.")

add("crispy-tofu-veg-quinoa-peanut","Crispy Baked Tofu & Roasted Veg over Quinoa with Peanut-Ginger Sauce","entrees",2,20,55,"skillet",[
 I("firm or extra-firm tofu",14,"oz",397,"tofu"),
 I("frozen broccoli",1.5,"cup",140,"broccoli_frozen"),
 I("carrots, cut into sticks or coins",2,"",120,"carrot"),
 I("quinoa (dry)",0.5,"cup",85,"quinoa"),
 I("water, for the quinoa",1,"cup",237,"water"),
 I("soy sauce, divided",3,"tbsp",48,"soy_sauce"),
 I("toasted sesame oil",1,"tbsp",13.6,"sesame_oil"),
 I("olive oil",1,"tbsp",13.5,"olive_oil"),
 I("cornstarch",1.5,"tbsp",12,"cornstarch"),
 I("creamy peanut butter",2,"tbsp",32,"peanut_butter"),
 I("honey",1,"tsp",7,"honey"),
 I("ground ginger",0.5,"tsp",0.9,"ginger_ground"),
 I("garlic powder",0.5,"tsp",1.5,"garlic_powder"),
 I("warm water",2,"tbsp",30,"water"),
 I("garlic cloves, minced",2,"",6,"garlic"),
 I("sesame seeds, for garnish",1,"tsp",3,"sesame_seeds"),
 I("coarse sea salt",0.5,"tsp",2.4,"salt")],[
 ("Press the tofu","Drain {0}, wrap it in a clean towel and set something heavy on top. Press for at least 20 minutes.",1200),
 ("Coat the tofu","Heat the oven to 425°F. Cut the tofu into 1-inch cubes and toss with half the soy sauce, {6} and {8} until evenly coated.",0),
 ("Roast","Spread the tofu on one side of a large sheet pan. Toss {1} and {2} with {7} and {16} and spread on the other side. Roast 25–30 minutes, flipping the tofu halfway, until the tofu is golden and crisp and the vegetables are charred in spots.",1800),
 ("Cook the quinoa","Rinse {3} and add to a pot with {4}. Bring to a boil, then cover, lower the heat and cook 15 minutes. Fluff with a fork.",900),
 ("Make the peanut sauce","Whisk {9}, the remaining soy sauce, {10}, {11}, {12}, {14} and {13} until smooth and pourable. Add more water if it's too thick.",0),
 ("Assemble","Divide the quinoa between bowls, top with the tofu and vegetables, drizzle with the peanut sauce and finish with {15}.",0)],
 notes="Freezing: freeze the tofu, vegetables and quinoa together and the sauce separately. Reheat the sauce on the stove with a splash of water.")

add("frittata-di-zucchine","Frittata di Zucchine","entrees",4,20,30,"skillet",[
 I("extra-virgin olive oil, divided",6,"tbsp",81,"olive_oil"),
 I("large onions, sliced thin",2,"",300,"onion"),
 I("zucchini, trimmed and chopped",1.25,"lb",567,"zucchini"),
 I("eggs",5,"",250,"egg"),
 I("salt and pepper, to taste",None,"",2,"salt"),
 I("pecorino or Parmesan cheese, grated",3.5,"oz",99,"parmesan"),
 I("bread crumbs",3,"tbsp",21,"breadcrumbs"),
 I("chopped fresh parsley",1,"tbsp",4,"parsley")],[
 ("Soften the onions","Warm half of {0} in a skillet over medium heat. Add {1} and cook, stirring occasionally, until translucent, about 3 minutes.",180),
 ("Cook the zucchini","Add {2} and cook, stirring occasionally, until tender, about 10 minutes. Take off the heat and let cool.",600),
 ("Mix the eggs","Whisk {3} in a bowl with salt and pepper. Whisk in {5}, {6} and {7}, then fold in the cooled vegetables.",0),
 ("Cook the first side","Warm the remaining olive oil in a large skillet over medium-low heat. Add the egg mixture, cover and cook until the bottom is set, 5–8 minutes.",480),
 ("Flip and finish","Lift one edge to check that the bottom is golden. When it is, put a large plate over the pan, turn the frittata out onto it, then slide it back into the pan. Cook until browned on the other side, 3–4 minutes. Serve right away.",240)],
 src="The Encyclopedia of Mediterranean",page=137)

add("pampanella-molisana","Pampanella Molisana","entrees",4,15,140,"skillet",[
 I("chili powder",2,"tbsp",16,"chili_powder"),
 I("sweet paprika",2,"tbsp",14,"paprika"),
 I("garlic cloves, minced",4,"",12,"garlic"),
 I("salt, to taste",None,"",3,"salt"),
 I("pork tenderloin",2,"lb",907,"pork_tenderloin"),
 I("white wine vinegar",2,"tbsp",30,"white_wine_vinegar")],[
 ("Mix the rub","Heat the oven to 350°F. Stir together {0}, {1}, {2} and salt in a bowl.",0),
 ("Score and season","Cut into {4} every ½ inch without cutting all the way through, so the tenderloin stays in one piece. Rub the seasoning all over the pork, put it in a roasting pan and cover with foil.",0),
 ("Roast","Roast for 2 hours.",7200),
 ("Brown","Take the pork out, drizzle with {5} and return it to the oven uncovered. Roast until nicely browned, about 10 minutes.",600),
 ("Rest","Let the pork rest for a few minutes before serving.",300)],
 src="The Encyclopedia of Mediterranean",page=138)

add("pasta-con-mollica-pepe-rosso","Pasta con Mollica e Pepe Rosso","entrees",4,15,25,"bowl",[
 I("extra-virgin olive oil, divided",0.25,"cup",54,"olive_oil"),
 I("garlic cloves, halved",3,"",9,"garlic"),
 I("cayenne pepper, to taste",None,"",0.5,"cayenne"),
 I("stale bread, crusts removed, crumbled",7,"oz",198,"bread"),
 I("salt, to taste",None,"",3,"salt"),
 I("spaghetti",1,"lb",454,"spaghetti")],[
 ("Infuse the oil","Warm three-quarters of {0} in a large skillet over medium heat. Add {1} and cook, stirring often, for 2 minutes.",120),
 ("Add the cayenne","Stir in a generous amount of cayenne, then take off the heat and set aside.",0),
 ("Toast the bread crumbs","Warm the remaining olive oil in another large skillet over medium heat. Add {3} and cook, stirring, until browned.",0),
 ("Cook the pasta","Bring a large saucepan of water to a boil, salt it, return to a full boil and add {5}. Cook until al dente.",0),
 ("Toss","Drain the pasta and put it in a serving dish. Add the garlic oil and bread crumbs, toss quickly and serve.",0)],
 src="The Encyclopedia of Mediterranean",page=138)

add("sarde-a-beccafico","Sarde a Beccafico","entrees",4,20,60,"fish",[
 I("extra-virgin olive oil, plus more as needed",7,"tbsp",95,"olive_oil"),
 I("bread crumbs",1,"cup",108,"breadcrumbs"),
 I("orange, juiced",0.5,"",40,"orange"),
 I("raisins",0.33,"cup",48,"raisins"),
 I("pine nuts",0.33,"cup",45,"pine_nuts"),
 I("anchovies in olive oil, drained and chopped",7,"",28,"anchovies"),
 I("chopped fresh parsley",2,"tbsp",8,"parsley"),
 I("garlic clove, minced",1,"",3,"garlic"),
 I("sugar",1,"tbsp",12.5,"sugar"),
 I("salt and pepper, to taste",None,"",2,"salt"),
 I("fresh sardines, cleaned, deboned and rinsed",2.2,"lb",998,"sardines"),
 I("bay leaves",4,"",0.6,"bay_leaf"),
 I("orange, sliced",0.5,"",65,"orange")],[
 ("Toast the bread crumbs","Heat the oven to 350°F and coat a baking dish with olive oil. Warm 2 tablespoons of the olive oil in a large skillet over medium-high heat. Add {1} and cook, stirring occasionally, until golden, 5–7 minutes.",360),
 ("Make the filling","Set aside 2 tablespoons of the toasted crumbs. Put the rest in a bowl with {2}, {3}, {4}, {5}, {6}, {7}, {8} and 2 tablespoons of the olive oil. Stir and season with salt and pepper.",0),
 ("Fill and roll","Top {10} with the filling, roll them up from head to tail and pack them tightly in the baking dish so they don't open.",0),
 ("Top","Tuck {11} and {12} between the sardines, drizzle with the remaining olive oil and sprinkle with the reserved crumbs.",0),
 ("Bake","Bake until the sardines are cooked through and starting to brown, 10–15 minutes.",720)],
 src="The Encyclopedia of Mediterranean",page=142)

add("spaghetti-al-tonno","Spaghetti al Tonno","entrees",4,20,60,"bowl",[
 I("avocado oil",2,"tbsp",27,"avocado_oil"),
 I("garlic cloves, minced",3,"",9,"garlic"),
 I("small yellow onion, minced",1,"",70,"onion"),
 I("red pepper flakes",0.125,"tsp",0.25,"cayenne"),
 I("tomato passata (strained tomatoes)",3,"cup",735,"passata"),
 I("salt and pepper, to taste",None,"",2,"salt"),
 I("spaghetti",1,"lb",454,"spaghetti"),
 I("tuna in olive oil, drained",6,"oz",170,"tuna_oil"),
 I("sprigs fresh parsley, chopped",4,"",4,"parsley"),
 I("water, for the sauce",2,"cup",473,"water")],[
 ("Soften the onion","Warm {0} in a medium saucepan over medium-low heat. Add {1} and {2} and cook, stirring often, until the onion starts to soften, about 5 minutes.",300),
 ("Add the passata","Add {3} and {4}, season with salt and pepper and stir well.",0),
 ("Simmer","Add {9} and bring to a boil. Cover, lower the heat to medium-low and cook until thickened, about 45 minutes.",2700),
 ("Cook the pasta","While the sauce simmers, bring a large pot of water to a boil, salt it and cook {6} until al dente, 6–8 minutes.",480),
 ("Add the tuna","Stir {7} into the sauce and simmer about 5 minutes.",300),
 ("Serve","Drain the pasta and toss with some of the sauce. Top each portion with more sauce and {8}.",0)],
 notes="The book says 4 to 6 servings.",
 src="The Encyclopedia of Mediterranean",page=143)

add("scurdijata","Scurdijata","entrees",4,20,30,"pot",[
 I("extra-virgin olive oil",6,"tbsp",81,"olive_oil"),
 I("stale bread, chopped",1,"lb",454,"bread"),
 I("garlic cloves",2,"",6,"garlic"),
 I("hot chile pepper, minced",0.5,"",5,"chile_fresh"),
 I("cooked chickpeas or peas",1.5,"lb",680,"chickpeas"),
 I("cooked leafy vegetables (chicory, beet greens, turnip greens or broccoli rabe)",2,"lb",907,"greens"),
 I("salt and pepper, to taste",None,"",2,"salt")],[
 ("Fry the bread","Cook {0} and {1} in a large skillet over medium heat, stirring occasionally, until the bread is golden. Lift out with a slotted spoon and drain on a paper towel-lined plate.",0),
 ("Flavour the oil","Add {2} and {3} to the pan and cook, stirring often, for 2 minutes. Remove and discard them.",120),
 ("Cook the greens","Add {4} and {5}, season with salt and pepper and cook, stirring hard and lightly mashing the chickpeas, for 10 minutes.",600),
 ("Serve","Stir in the fried bread. Serve warm or cold.",0)],
 src="The Encyclopedia of Mediterranean",page=143)

add("chicken-bstilla","Chicken B'stilla","entrees",4,60,150,"skillet",[
 I("extra-virgin olive oil, divided",0.5,"cup",108,"olive_oil"),
 I("chopped onions",1,"cup",160,"onion"),
 I("kosher salt",0.5,"tsp",1.5,"salt"),
 I("garlic clove, minced",1,"",3,"garlic"),
 I("grated fresh ginger",2,"tsp",4,"ginger_fresh"),
 I("turmeric",0.5,"tsp",1.5,"turmeric"),
 I("paprika",0.5,"tsp",1.15,"paprika"),
 I("water",2,"cup",473,"water"),
 I("boneless, skinless chicken thighs, cut into ½-inch-wide strips",1,"lb",454,"chicken_thigh"),
 I("eggs, beaten",4,"",200,"egg"),
 I("chopped fresh cilantro",2,"tbsp",2,"cilantro"),
 I("chopped fresh parsley",2,"tbsp",8,"parsley"),
 I("slivered almonds, toasted",0.75,"cup",81,"almonds"),
 I("confectioners' sugar, divided",2,"tbsp",15,"powdered_sugar"),
 I("cinnamon, divided",2,"tsp",5.2,"cinnamon"),
 I("frozen phyllo dough, thawed",0.5,"lb",227,"phyllo")],[
 ("Soften the onions","Warm 1 tablespoon of the olive oil in a medium saucepan over medium heat. Add {1} and {2} and cook, stirring occasionally, until starting to soften, about 5 minutes.",300),
 ("Add the spices","Add {3}, {4}, {5} and {6} and cook, stirring constantly, until fragrant, about 1 minute. Add {7} and bring to a boil.",60),
 ("Poach the chicken","Lower the heat to a simmer and add {8}. Cook until the chicken can be shredded, about 15 minutes. Remove the chicken, shred it and let it cool.",900),
 ("Set the eggs","Lower the heat to low, pour in {9} in a slow stream and cook until just set, 2–3 minutes. Take off the heat, fold in the chicken, {10} and {11}, and let cool.",180),
 ("Make the almond layer","Heat the oven to 375°F. Stir together {12}, 1½ tablespoons of the confectioners' sugar and half of the cinnamon.",0),
 ("Layer the phyllo","Brush a medium cast-iron skillet with olive oil. Lay 1 sheet of {15} in the pan, hanging over the sides, and brush with oil. Lay another sheet on top, 2 inches to the right of the first, and brush with oil. Repeat with 8 more sheets. Keep the sheets you aren't using covered so they don't dry out.",0),
 ("Fill","Pour the chicken mixture over the phyllo, then spread the almond mixture on top in an even layer.",0),
 ("Top","On a sheet of parchment, brush a sheet of phyllo with oil. Repeat with 3 more sheets, brushing each one, then fold the stack in half like a book. Lay it on the filling and fold the overhanging phyllo over the top.",0),
 ("Bake","Mix the remaining confectioners' sugar and cinnamon and sprinkle over the top. Bake until crisp and golden, about 40 minutes. Let cool briefly before serving.",2400)],
 notes="The book says 4 to 6 servings.",
 src="The Encyclopedia of Mediterranean",page=144)

add("braised-pork-horiatiki-skordalia","Braised Pork with Horiatiki Salad & Skordalia","entrees",6,45,180,"pot",[
 I("extra-virgin olive oil, divided",3,"tbsp",40,"olive_oil"),
 I("boneless pork shoulder, cut into 1-inch cubes",2,"lb",907,"pork_shoulder"),
 I("salt and pepper, to taste",None,"",3,"salt"),
 I("onions, chopped",2,"",220,"onion"),
 I("celery stalk, chopped",1,"",40,"celery"),
 I("carrot, peeled and cut into thin half-moons",1,"",60,"carrot"),
 I("fresh thyme",1,"tsp",1,"thyme"),
 I("garlic cloves, minced",2,"",6,"garlic"),
 I("chicken stock, for deglazing",0.75,"cup",180,"chicken_broth"),
 I("diced tomatoes, drained",1,"can (14 oz)",260,"diced_tomatoes"),
 I("kalamata olives, pits removed",0.5,"cup",70,"olives"),
 I("chicken stock",4,"cup",960,"chicken_broth"),
 I("bay leaf",1,"",0.2,"bay_leaf"),
 I("dried oregano",1,"tbsp",3,"oregano"),
 I("Skordalia (p. 509), for serving",None,"",0,"water",opt=True),
 I("Horiatiki Salad (p. 394), for serving",None,"",0,"water",opt=True)],[
 ("Brown the pork","Heat the oven to 300°F. Warm 1 tablespoon of the olive oil in a Dutch oven over medium heat. Season {1} with salt and pepper and brown it in batches, turning as needed, about 10 minutes. Move to a paper towel-lined plate.",600),
 ("Soften the vegetables","Add the remaining olive oil and {3} and cook, stirring occasionally, until softened, about 5 minutes. Add {4} and {5} and cook 3 minutes.",480),
 ("Build the braise","Add {6} and {7} and cook, stirring, for 1 minute. Add {8} and cook 3 minutes, scraping up the browned bits. Add {9}, {10}, {11}, {12} and {13}, return the pork to the pot and bring to a simmer.",240),
 ("Braise","Cover and braise in the oven until the pork is very tender and almost falling apart, about 2 hours.",7200),
 ("Serve","Serve with the skordalia and horiatiki salad.",0)],
 notes="Made without wine: the book uses ¾ cup white wine in step 3. Skordalia: p. 509. Horiatiki Salad: p. 394. Homemade chicken stock: p. 482.",
 src="The Encyclopedia of Mediterranean",page=146)

add("tiella-barese","Tiella Barese","entrees",4,50,120,"pot",[
 I("extra-virgin olive oil, divided",7,"tbsp",95,"olive_oil"),
 I("mussels, rinsed well and debearded",2.2,"lb",998,"mussels",ng=250),
 I("onions, sliced thin",3,"",330,"onion"),
 I("potatoes, peeled and sliced thin",6,"",1020,"potato"),
 I("cherry tomatoes, quartered",1,"lb",454,"cherry_tomatoes"),
 I("garlic clove, minced",1,"",3,"garlic"),
 I("finely chopped fresh parsley, divided",6,"tbsp",23,"parsley"),
 I("salt and pepper, to taste",None,"",3,"salt"),
 I("arborio rice",0.75,"lb",340,"arborio"),
 I("grated pecorino cheese",3.5,"oz",99,"pecorino"),
 I("bread crumbs",3,"tbsp",21,"breadcrumbs")],[
 ("Steam the mussels","Warm 3 tablespoons of the olive oil in a deep pot over medium heat. Add {1}, cover and cook until most have opened, about 5 minutes. Throw out any that stay closed. Strain, saving the liquid, then strain the liquid again and set it aside.",300),
 ("Split the mussels","Pull the shells apart and keep the halves with the mussels in them.",0),
 ("Layer the base","Coat a Dutch oven with 2 tablespoons of the olive oil and cover the bottom with {2}. Layer half of {3}, half of {4}, {5} and half of {6} on top, and season with salt and pepper.",0),
 ("Add the mussels","Arrange the mussels on top with the insides of the shells facing up.",0),
 ("Add the rice","Cover the mussels with {8}, filling the shells and the gaps. Season with salt and pepper and drizzle with the remaining olive oil and the saved mussel liquid.",0),
 ("Top","Layer the remaining potatoes and tomatoes on top. Add the remaining parsley, season with salt and pepper, and sprinkle with {9} and {10}.",0),
 ("Add water","Pour in water until the rice is covered, keeping it below the top layer.",0),
 ("Bake covered","Heat the oven to 360°F. Cover the pot, bring it to a boil over medium heat, then bake for 40 minutes.",2400),
 ("Crisp the top","Uncover and bake 20 minutes more, until the top is crunchy. Serve.",1200)],
 src="The Encyclopedia of Mediterranean",page=147)

add("pasta-ragu-di-polpo","Pasta al Ragù di Polpo","entrees",4,50,80,"pot",[
 I("fresh octopus",2,"lb",907,"octopus"),
 I("extra-virgin olive oil",0.25,"cup",54,"olive_oil"),
 I("garlic clove",1,"",3,"garlic"),
 I("yellow onion, finely diced",0.5,"",55,"onion"),
 I("hot chile pepper, minced",0.5,"",7,"chile_fresh"),
 I("vegetable stock",0.5,"cup",120,"veg_broth"),
 I("whole peeled tomatoes, lightly crushed",2,"lb",907,"whole_tomatoes"),
 I("bay leaf",1,"",0.2,"bay_leaf"),
 I("salt, to taste",None,"",3,"salt"),
 I("scialatielli (p. 229) or other long pasta",1,"lb",454,"spaghetti"),
 I("fresh parsley, chopped, for garnish",None,"",4,"parsley")],[
 ("Prep the octopus","Rinse {0} well under cold water and let it dry. Cut it into large pieces, leaving 4 tentacles whole.",0),
 ("Soften the aromatics","Warm {1} in a large, deep skillet over medium heat. Add {2}, {3} and {4} and cook, stirring often, for 5 minutes.",300),
 ("Brown the octopus","Add the octopus and cook, stirring often, until browned. Add {5}, raise the heat to medium-high and cook until it has evaporated.",0),
 ("Simmer","Remove and discard the garlic. Add {6} and {7}, lower the heat to low and season with salt. Cook until the sauce has thickened and the octopus is tender, 30–35 minutes.",2100),
 ("Cook the pasta","Bring a large saucepan of water to a boil, salt it, return to a full boil and add {9}. Cook until al dente.",0),
 ("Toss","Drain the pasta, add it to the sauce and toss to combine.",0),
 ("Serve","Top each portion with a whole tentacle and some parsley.",0)],
 notes="Made without wine: the book uses ½ cup dry white wine in step 3. Scialatielli: p. 229.",
 src="The Encyclopedia of Mediterranean",page=148)

add("orecchiette-cime-di-rapa","Orecchiette con Cime di Rapa","entrees",4,40,60,"bowl",[
 I("salt, to taste",None,"",3,"salt"),
 I("turnip greens, rinsed well, woody stems removed",2.2,"lb",998,"greens"),
 I("extra-virgin olive oil, plus more as needed",0.25,"cup",58,"olive_oil"),
 I("garlic cloves, halved",2,"",6,"garlic"),
 I("hot chile pepper, stem and seeds removed, chopped",1,"",14,"chile_fresh"),
 I("anchovies in olive oil, drained and chopped",8,"",32,"anchovies"),
 I("bread crumbs",0.25,"cup",27,"breadcrumbs"),
 I("orecchiette (p. 221)",1,"lb",454,"orecchiette")],[
 ("Blanch the greens","Bring a large saucepan of salted water to a boil. Add {1} and cook until just tender, about 5 minutes. Drain and set aside.",300),
 ("Flavour the oil","Warm {2} in a large, deep skillet over medium heat. Add {3}, {4} and {5} and cook, stirring often, for 2 minutes. Take off the heat.",120),
 ("Toast the bread crumbs","Lightly oil a small skillet and warm it over medium heat. Add {6} and cook, stirring occasionally, until browned, about 5 minutes.",300),
 ("Cook the pasta","Bring a large saucepan of water to a boil, salt it, return to a full boil and add {7}. Cook until al dente.",0),
 ("Add the greens","Add the greens to the garlic mixture and cook over medium heat for 2–3 minutes, tossing to combine.",150),
 ("Serve","Drain the pasta, add it to the sauce and toss. Top with the toasted bread crumbs.",0)],
 notes="Homemade orecchiette: p. 221.",
 src="The Encyclopedia of Mediterranean",page=149)

add("seared-shrimp-skewers","Seared Shrimp Skewers","entrees",4,30,120,"fish",[
 I("extra-virgin olive oil",0.33,"cup",72,"olive_oil"),
 I("garlic cloves, minced",5,"",15,"garlic"),
 I("lime, zested and juiced",1,"",32,"lime_juice"),
 I("paprika",1,"tsp",2.3,"paprika"),
 I("ground ginger",0.5,"tsp",0.9,"ginger_ground"),
 I("cumin",0.5,"tsp",1.05,"cumin"),
 I("kosher salt",0.5,"tsp",1.5,"salt"),
 I("cayenne pepper",0.25,"tsp",0.45,"cayenne"),
 I("large shrimp, shells removed, deveined",1,"lb",454,"shrimp"),
 I("fresh cilantro, chopped, for garnish",None,"",2,"cilantro"),
 I("Roasted Garlic Aioli (Appendix, p. 516), for serving",None,"",0,"water",opt=True),
 I("Cauliflower Cakes (Salads & Sides, p. 340), for serving",None,"",0,"water",opt=True),
 I("lime wedges, for serving",None,"",0,"water",opt=True)],[
 ("Make the marinade","Whisk together {0}, {1}, {2}, {3}, {4}, {5}, {6} and {7} in a mixing bowl.",0),
 ("Marinate","Thread {8} onto skewers. Put the skewers in a large resealable bag, add the marinade and refrigerate for 1 hour.",3600),
 ("Sear","Warm a cast-iron skillet over medium-high heat. Cook the skewers until just browned on both sides, 3–4 minutes.",240),
 ("Serve","Divide the skewers between plates, garnish with cilantro and serve with the aioli, cauliflower cakes and lime wedges.",0)],
 src="The Encyclopedia of Mediterranean",page=154)

add("cauliflower-cakes","Cauliflower Cakes","sides",4,30,90,"leaf",[
 I("head of cauliflower, trimmed and cut into small florets",1,"",600,"cauliflower"),
 I("extra-virgin olive oil, divided",0.25,"cup",54,"olive_oil"),
 I("turmeric",1,"tsp",3,"turmeric"),
 I("coriander",0.5,"tsp",0.9,"coriander"),
 I("ground ginger",0.25,"tsp",0.45,"ginger_ground"),
 I("kosher salt",1,"tsp",3,"salt"),
 I("black pepper",0.25,"tsp",0.6,"black_pepper"),
 I("goat cheese",6,"oz",170,"goat_cheese"),
 I("scallions, trimmed and sliced thin",3,"",45,"scallion"),
 I("egg, beaten",1,"",50,"egg"),
 I("garlic cloves, minced",2,"",6,"garlic"),
 I("lemon, zested",1,"",2,"lemon_zest"),
 I("all-purpose flour",0.33,"cup",42,"flour")],[
 ("Roast the cauliflower","Heat the oven to 425°F. Toss {0} with 2 tablespoons of the olive oil, {2}, {3}, {4}, {5} and {6}. Spread in a single layer on a baking sheet and roast until tender and lightly browned, about 10 minutes.",600),
 ("Mash","Transfer the cauliflower to a mixing bowl and mash until smooth. Let it cool.",0),
 ("Mix","Gently fold in {7}, {8}, {9}, {10} and {11} until evenly mixed. Stir in {12}.",0),
 ("Shape and chill","Divide the mixture into 4 pieces and shape each into a ½-inch-thick patty. Put the patties on a plate, cover and refrigerate for 30 minutes.",1800),
 ("Fry","Warm the remaining olive oil in a large skillet over medium heat. Cook the patties until golden brown on both sides, about 10 minutes. Serve right away.",600)],
 src="The Encyclopedia of Mediterranean",page=340)

add("roasted-garlic-aioli","Roasted Garlic Aioli","appendix",8,10,40,"jar",[
 I("head of garlic",1,"",50,"garlic"),
 I("extra-virgin olive oil, plus more as needed",0.5,"cup",108,"olive_oil"),
 I("salt and pepper, to taste",None,"",1.5,"salt"),
 I("egg yolk",1,"",17,"egg_yolk"),
 I("fresh lemon juice",1,"tsp",5,"lemon_juice")],[
 ("Prep the garlic","Heat the oven to 350°F. Cut ½ inch off the top of {0}. Set it on a piece of foil, drizzle with olive oil and season with salt.",0),
 ("Roast","Roast until the cloves are soft and caramelized, about 30 minutes. Squeeze the cloves out of their skins into a mixing bowl.",1800),
 ("Emulsify","Add {3} and {4} and whisk. Whisking constantly, add the olive oil in a slow stream. When it has all emulsified, season with salt and pepper.",0)],
 yu="tbsp",src="The Encyclopedia of Mediterranean",page=516)

add("smoked-egg-aioli","Smoked Egg Aioli","appendix",16,20,45,"jar",[
 I("egg yolks",2,"",34,"egg_yolk"),
 I("wood chips",0.33,"cup",15,"wood_chips"),
 I("white vinegar",1,"tbsp",15,"white_vinegar"),
 I("kosher salt",1,"tsp",3,"salt"),
 I("avocado oil",1,"cup",218,"avocado_oil")],[
 ("Set up","Put {0} in a metal bowl and set the bowl in a roasting pan.",0),
 ("Smoke the yolks","Warm {1} in a cast-iron skillet over high heat. Take the pan off the heat, light the chips and set the skillet in the roasting pan next to the bowl. Cover the roasting pan with foil and let the smoke flavour the yolks for 20 minutes.",1200),
 ("Rest","Put the yolks and {2} in a bowl, gently break the yolks and let sit for 5 minutes.",300),
 ("Emulsify","Add {3}. Slowly drizzle in {4} while beating with an electric mixer or immersion blender until thick and creamy. Use right away or refrigerate.",0)],
 yu="tbsp",src="The Encyclopedia of Mediterranean",page=516)

add("salmon-dill-yogurt-sweet-potatoes","Baked Salmon with Dill Yogurt, Sweet Potatoes & Green Beans","entrees",2,15,40,"fish",[
 I("sweet potatoes, cut into ¾-inch cubes",1,"lb",454,"sweet_potato"),
 I("green beans, trimmed (fresh or frozen)",8,"oz",227,"green_beans"),
 I("olive oil, divided",2,"tbsp",27,"olive_oil"),
 I("dried oregano",1,"tsp",1,"oregano"),
 I("garlic powder",0.5,"tsp",1.5,"garlic_powder"),
 I("salt, divided",0.75,"tsp",4.5,"salt"),
 I("salmon fillets (about 6 oz each)",2,"",340,"salmon"),
 I("plain Greek yogurt",0.5,"cup",120,"greek_yogurt"),
 I("chopped fresh dill (or 1 tsp dried)",1,"tbsp",3,"dill"),
 I("garlic clove, grated",1,"",3,"garlic")],[
 ("Roast the sweet potatoes","Heat the oven to 425°F. Toss {0} on a sheet pan with 1 tablespoon of the olive oil, half the oregano, {4} and a pinch of salt. Roast for 15 minutes.",900),
 ("Add the beans and salmon","Push the sweet potatoes to one side. Toss {1} on the pan with a little of the olive oil and a pinch of salt. Rub {6} with the rest of the olive oil, the rest of the oregano and a pinch of salt and lay them on the pan. Roast 10–12 minutes, until the salmon flakes easily.",720),
 ("Make the dill yogurt","Stir together {7}, {8}, {9} and a pinch of salt.",0),
 ("Serve","Plate the salmon and vegetables and spoon the dill yogurt over the salmon.",0)])

add("greek-pork-rice-bowls","Greek Pork & Rice Bowls with Cucumber Yogurt","entrees",2,20,30,"bowl",[
 I("jasmine or basmati rice (dry)",0.5,"cup",93,"rice_dry"),
 I("water, for the rice",1,"cup",237,"water"),
 I("ground pork",0.75,"lb",340,"ground_pork"),
 I("olive oil",1,"tsp",4.5,"olive_oil"),
 I("dried oregano",1.5,"tsp",1.5,"oregano"),
 I("ground cumin",0.5,"tsp",1,"cumin"),
 I("ground coriander",0.5,"tsp",0.9,"coriander"),
 I("garlic powder",1,"tsp",3,"garlic_powder"),
 I("cinnamon",0.25,"tsp",0.65,"cinnamon"),
 I("salt, divided",0.75,"tsp",4.5,"salt"),
 I("baby spinach",3,"cup",90,"spinach"),
 I("cucumber, diced",0.5,"",150,"cucumber"),
 I("plain Greek yogurt",0.5,"cup",120,"greek_yogurt"),
 I("chopped fresh dill (or ½ tsp dried)",1,"tbsp",3,"dill"),
 I("kalamata olives",0.25,"cup",35,"olives")],[
 ("Cook the rice","Rinse {0} and add to a pot with {1}. Bring to a boil, then cover, lower the heat and cook 15–18 minutes. Leave covered off the heat.",1080),
 ("Brown the pork","Heat {3} in a large skillet over medium-high heat. Add {2} and cook, breaking it up, until browned and cooked through, 7–8 minutes. Spoon off and discard the fat.",480),
 ("Season","Stir in {4}, {5}, {6}, {7}, {8} and most of the salt and cook for 1 minute. Add {10} and stir until wilted, 1–2 minutes.",120),
 ("Make the cucumber yogurt","Stir together {12}, {11}, {13} and the rest of the salt.",0),
 ("Assemble","Divide the rice between bowls and top with the pork and spinach, the cucumber yogurt and {14}.",0)])

add("spinach-feta-orzo-chickpeas","One-Pot Spinach & Feta Orzo with Chickpeas","entrees",2,15,25,"pot",[
 I("olive oil",1,"tbsp",13.5,"olive_oil"),
 I("garlic cloves, minced",2,"",6,"garlic"),
 I("orzo (dry)",0.5,"cup",90,"orzo"),
 I("water",1.25,"cup",296,"water"),
 I("salt",0.5,"tsp",3,"salt"),
 I("dried oregano",1,"tsp",1,"oregano"),
 I("chickpeas, drained and rinsed",1,"can (15 oz)",240,"chickpeas"),
 I("baby spinach",4,"cup",120,"spinach"),
 I("crumbled feta, divided",3,"oz",85,"feta"),
 I("chopped fresh dill (or 1 tsp dried)",1,"tbsp",3,"dill"),
 I("pepitas or chopped walnuts",3,"tbsp",24,"pepitas")],[
 ("Toast the orzo","Warm {0} in a medium pot over medium heat. Add {1} and {2} and stir for 2 minutes, until the orzo smells toasty.",120),
 ("Simmer","Add {3}, {4} and {5}. Bring to a boil, then cover and cook on low, stirring once or twice, until the orzo is tender and most of the water is absorbed, about 10 minutes.",600),
 ("Add the chickpeas and spinach","Stir in {6} and {7} until the spinach wilts and the chickpeas are hot, 2–3 minutes.",180),
 ("Finish","Take off the heat and stir in half of the feta and {9}. Top with the rest of the feta and {10}.",0)])

add("stuffed-mackerel","Stuffed Mackerel","entrees",2,30,75,"fish",[
 I("extra-virgin olive oil, divided",2,"tbsp",27,"olive_oil"),
 I("red onion, chopped",0.5,"",55,"onion"),
 I("red bell pepper, chopped",0.5,"",60,"bell_pepper"),
 I("green bell pepper, chopped",0.5,"",60,"bell_pepper"),
 I("garlic cloves, minced",2,"",6,"garlic"),
 I("fresh thyme",1,"tsp",1,"thyme"),
 I("chopped green olives",0.25,"cup",34,"green_olives"),
 I("lemon, zested and juiced",1,"",45,"lemon_juice"),
 I("chopped fresh parsley",1,"tbsp",4,"parsley"),
 I("panko, toasted",0.25,"cup",15,"breadcrumbs"),
 I("salt and pepper, to taste",None,"",2,"salt"),
 I("mackerel (10 oz each), gutted, cleaned and butterflied",2,"",567,"mackerel",ng=340),
 I("Braised Green Beans (p. 382), for serving",None,"",0,"water",opt=True)],[
 ("Cook the vegetables","Heat the oven to 450°F. Warm 1 tablespoon of the olive oil in a large skillet over medium-high heat. Add {1}, {2} and {3} and cook, stirring occasionally, until browned, about 8 minutes.",480),
 ("Make the stuffing","Add {4} and {5} and cook, stirring constantly, for 1 minute. Take off the heat and fold in {6}, {7}, {8} and {9}. Season with salt and pepper.",60),
 ("Stuff the fish","Coat a baking sheet with the remaining olive oil. Lay {11} on it and season the insides with salt and pepper. Fill with the stuffing and tie closed with kitchen twine.",0),
 ("Roast","Season the outside with salt and pepper and roast until the fish reaches 135°F inside, about 10 minutes.",600),
 ("Serve","Cut off the twine and serve with the braised green beans.",0)],
 notes="Braised Green Beans: p. 382.",
 src="The Encyclopedia of Mediterranean",page=92)

add("risi-e-bisi","Risi e Bisi","entrees",4,30,60,"pot",[
 I("extra-virgin olive oil",2,"tbsp",27,"olive_oil"),
 I("thinly sliced prosciutto, cut into ¼-inch-wide strips",6,"oz",170,"prosciutto"),
 I("shallots, minced",2,"",80,"shallot"),
 I("garlic clove, minced",1,"",3,"garlic"),
 I("arborio rice",1,"cup",200,"arborio"),
 I("chicken stock, for deglazing",0.5,"cup",120,"chicken_broth"),
 I("chicken stock (p. 482), warmed, as needed",None,"",960,"chicken_broth"),
 I("frozen peas",1,"lb",454,"peas_frozen"),
 I("grated Parmesan cheese",1,"cup",100,"parmesan"),
 I("lemon, juiced",0.5,"",22,"lemon_juice"),
 I("salt and pepper, to taste",None,"",2,"salt"),
 I("fresh parsley, chopped, for garnish",None,"",4,"parsley")],[
 ("Crisp the prosciutto","Warm {0} in a large saucepan over medium-high heat. Add {1} and cook, stirring often, until golden and crisp, about 5 minutes. Lift out with a slotted spoon onto a paper towel-lined plate.",300),
 ("Soften the shallots","Add {2} and cook, stirring occasionally, until they start to soften, about 3 minutes.",180),
 ("Toast the rice","Add {3} and {4} and cook, stirring often, for 2 minutes. Add {5} and stir until the rice has absorbed it.",120),
 ("Add the stock","Stirring constantly, add the warm stock ¼ cup at a time, letting each addition absorb before adding more, until the rice is tender, about 15 minutes. This usually takes 3–4 cups.",900),
 ("Add the peas","Add {7} and cook, stirring often, until warmed through, 4–5 minutes.",300),
 ("Finish","Stir in {8} and {9} and season with salt and pepper. Top with the crispy prosciutto and parsley.",0)],
 notes="Made without wine: the book uses ½ cup white wine in step 3. Homemade chicken stock: p. 482.",
 src="The Encyclopedia of Mediterranean",page=93)

add("toasted-pasta-crab","Toasted Pasta with Crab","entrees",4,15,45,"skillet",[
 I("extra-virgin olive oil, divided",0.25,"cup",54,"olive_oil"),
 I("angel hair pasta, broken into 2-inch pieces",0.5,"lb",227,"angel_hair"),
 I("onion, chopped",1,"",110,"onion"),
 I("garlic cloves, minced",3,"",9,"garlic"),
 I("chicken stock, for deglazing",0.25,"cup",60,"chicken_broth"),
 I("chicken stock (p. 482)",4,"cup",960,"chicken_broth"),
 I("bay leaf",1,"",0.2,"bay_leaf"),
 I("diced tomatoes, drained",1,"can (14 oz)",260,"diced_tomatoes"),
 I("paprika",1,"tsp",2.3,"paprika"),
 I("salt and pepper, to taste",None,"",2,"salt"),
 I("lump crabmeat",1,"lb",454,"crab"),
 I("fresh parsley, chopped, for garnish",None,"",4,"parsley")],[
 ("Toast the pasta","Heat the oven to 425°F. Put 1 tablespoon of the olive oil and {1} in a large cast-iron skillet and toast over medium-high heat until browned, about 8 minutes. Move the pasta to a bowl.",480),
 ("Soften the onion","Wipe out the skillet, add the remaining olive oil and warm it over medium heat. Add {2} and cook, stirring occasionally, until softened, about 5 minutes. Add {3} and cook, stirring constantly, for 1 minute.",360),
 ("Simmer the pasta","Add {4} and cook 2–3 minutes, scraping up the browned bits. Add {5}, {6}, {7} and {8} and bring to a boil. Lower the heat, add the pasta and simmer until tender, about 10 minutes.",780),
 ("Bake","Season with salt and pepper, add {10}, then put the pan in the oven and bake until the pasta is crisp, about 5 minutes.",300),
 ("Serve","Garnish with parsley.",0)],
 notes="Made without wine: the book uses ¼ cup white wine in step 3. Homemade chicken stock: p. 482.",
 src="The Encyclopedia of Mediterranean",page=94)

add("ratatouille-poached-eggs","Ratatouille with Poached Eggs","entrees",6,30,60,"pot",[
 I("extra-virgin olive oil",0.25,"cup",54,"olive_oil"),
 I("chopped onion",1,"cup",160,"onion"),
 I("garlic cloves, minced",4,"",12,"garlic"),
 I("tomato paste",2,"tbsp",32,"tomato_paste"),
 I("chopped red bell pepper",1,"cup",150,"bell_pepper"),
 I("chopped yellow bell pepper",1,"cup",150,"bell_pepper"),
 I("chopped zucchini",1,"cup",124,"zucchini"),
 I("water",0.5,"cup",118,"water"),
 I("dried herbes de Provence",2,"tbsp",5,"herbes"),
 I("salt and pepper, to taste",None,"",3,"salt"),
 I("eggs",6,"",300,"egg"),
 I("fresh basil leaves",0.25,"cup",6,"basil"),
 I("shaved Parmesan cheese",0.5,"cup",40,"parmesan")],[
 ("Soften the onion","Warm {0} in a Dutch oven over medium heat. Add {1} and cook, stirring occasionally, until softened, about 5 minutes. Add {2} and {3} and cook, stirring constantly, for 1 minute.",360),
 ("Add the peppers","Add {4} and {5} and cook, stirring occasionally, until softened, about 5 minutes.",300),
 ("Simmer","Add {6}, {7} and {8}. Cover and cook for 10 minutes, then uncover and cook until the liquid has reduced, about 5 minutes.",900),
 ("Poach the eggs","Season with salt and pepper. Use the back of a wooden spoon to make a well for each egg. Crack {10} gently into the wells, lower the heat to a simmer and cover. Cook until the whites are set, 6–8 minutes.",420),
 ("Serve","Spoon the ratatouille and eggs into bowls and top with {11} and {12}.",0)],
 src="The Encyclopedia of Mediterranean",page=98)

add("gnocchi-alla-sorrentina","Gnocchi alla Sorrentina","entrees",4,10,20,"pot",[
 I("gnocchi di patate (p. 243)",2,"lb",907,"gnocchi"),
 I("tomato sauce (p. 504)",3,"cup",735,"tomato_sauce"),
 I("fresh mozzarella cheese, drained and torn",0.75,"lb",340,"mozzarella"),
 I("grated Parmesan cheese",0.67,"cup",67,"parmesan")],[
 ("Cook the gnocchi","Bring a large saucepan of water to a boil. Add {0} and cook until they float.",0),
 ("Sauce the gnocchi","Drain the gnocchi and gently stir them into {1} in a large bowl.",0),
 ("Layer","Spread half of the gnocchi in a deep baking dish and top with half of {2} and half of {3}. Repeat with the rest of the gnocchi and cheeses.",0),
 ("Broil","Heat the broiler to high. Broil until the mozzarella has melted, 5–8 minutes. Serve right away.",420)],
 notes="Homemade gnocchi: p. 243. Tomato sauce: p. 504. Store-bought gnocchi and jarred sauce work too.",
 src="The Encyclopedia of Mediterranean",page=98)

add("spaghetti-alla-puttanesca","Spaghetti alla Puttanesca","entrees",4,10,25,"bowl",[
 I("tomatoes",1.1,"lb",500,"tomato"),
 I("extra-virgin olive oil",0.25,"cup",54,"olive_oil"),
 I("garlic clove, chopped",1,"",3,"garlic"),
 I("anchovies packed in kosher salt, rinsed and chopped",8,"",32,"anchovies"),
 I("red pepper flakes, to taste",None,"",0.3,"cayenne"),
 I("pitted Gaeta olives, chopped (heaping)",1,"cup",150,"olives"),
 I("capers packed in kosher salt, soaked, drained, squeezed dry and chopped",1,"tbsp",9,"capers"),
 I("finely chopped fresh Italian parsley, divided",2,"tbsp",8,"parsley"),
 I("salt, to taste",None,"",3,"salt"),
 I("spaghetti",14,"oz",397,"spaghetti"),
 I("pasta cooking water, reserved",0.25,"cup",59,"water")],[
 ("Peel the tomatoes","Bring a large saucepan of water to a boil. Boil {0} for 2 minutes, then drain and let cool. Peel them, remove the seeds and chop the flesh.",120),
 ("Start the sauce","Warm {1} in a large skillet over medium-low heat. Cook {2} for 2 minutes. Add {3} and red pepper flakes and cook for 1 minute.",180),
 ("Add the olives and capers","Stir in {5} and {6} and cook, stirring often, for 3 minutes.",180),
 ("Simmer","Add the tomatoes and half of the parsley and cook, stirring occasionally, until the tomatoes start to break down, about 20 minutes.",1200),
 ("Cook the pasta","Bring a large saucepan of water to a boil, salt it, return to a full boil and add {9}. Cook until very al dente. Save {10}, then drain.",0),
 ("Toss","Add the spaghetti and pasta water to the skillet, raise the heat to medium-high and toss. Cook until the pasta is al dente.",0),
 ("Serve","Stir in the remaining parsley.",0)],
 src="The Encyclopedia of Mediterranean",page=99)

add("braised-green-beans","Braised Green Beans","sides",2,20,45,"leaf",[
 I("extra-virgin olive oil, divided",2,"tbsp",27,"olive_oil"),
 I("onion, chopped",1,"",110,"onion"),
 I("dried oregano",1,"tsp",1,"oregano"),
 I("garlic cloves, minced",2,"",6,"garlic"),
 I("green beans, trimmed and cut into 2-inch pieces",0.5,"lb",227,"green_beans"),
 I("baby potatoes",0.5,"lb",227,"potato"),
 I("diced tomatoes, drained",1,"can (14 oz)",260,"diced_tomatoes"),
 I("tomato paste",1,"tbsp",16,"tomato_paste"),
 I("salt and pepper, to taste",None,"",2,"salt"),
 I("fresh lemon juice",1,"tsp",5,"lemon_juice"),
 I("fresh basil leaves, torn, for garnish",0.25,"cup",6,"basil"),
 I("water",1,"cup",237,"water")],[
 ("Soften the onion","Heat the oven to 450°F. Warm 1 tablespoon of the olive oil in a Dutch oven over medium-high heat. Add {1} and cook, stirring occasionally, until softened, about 5 minutes.",300),
 ("Simmer","Add {2} and {3} and cook, stirring constantly, for 1 minute. Add {4}, {5} and {11} and bring to a boil. Lower the heat and simmer for 10 minutes.",660),
 ("Braise","Stir in {6} and {7}, cover and braise in the oven until the potatoes are tender and the sauce has thickened, 15–20 minutes.",1080),
 ("Finish","Season with salt and pepper and stir in {9}. Drizzle with the remaining olive oil and garnish with {10}.",0)],
 notes="The book says 2 to 4 servings.",
 src="The Encyclopedia of Mediterranean",page=382)

add("gnocchi-di-patate","Gnocchi di Patate","entrees",8,60,120,"bowl",[
 I("starchy potatoes, peeled",2.2,"lb",998,"potato"),
 I("all-purpose flour, plus more as needed",10.6,"oz",300,"flour"),
 I("medium egg",1,"",44,"egg"),
 I("salt, to taste",None,"",3,"salt")],[
 ("Boil the potatoes","Put {0} in a large saucepan and cover with cold water. Bring to a boil and cook until a knife slides easily into the centres. Drain.",0),
 ("Mash","Sift {1} onto a work surface, put the potatoes on top and mash them.",0),
 ("Make the dough","Beat {2} with salt in a small bowl and add it to the potatoes. Work the mixture with your hands until it comes together as a soft, smooth dough. Use as little extra flour as you can, or the gnocchi will turn hard when cooked.",0),
 ("Shape","Cut the dough into pieces and roll each into a long log about ⅗ inch thick. Cut into 1-inch pieces. Roll each piece over a floured fork or gnocchi board, pressing gently, and set on a floured baking sheet.",0),
 ("Cook","Bring a large saucepan of water to a boil, salt it and return to a boil. Add the gnocchi and cook until they rise to the surface.",0)],
 src="The Encyclopedia of Mediterranean",page=243)

add("tomato-sauce","Tomato Sauce","appendix",4,15,45,"jar",[
 I("avocado oil",2,"tbsp",27,"avocado_oil"),
 I("large garlic clove, chopped",1,"",5,"garlic"),
 I("grated fresh ginger",1,"tsp",2,"ginger_fresh"),
 I("cinnamon stick",1,"",3,"cinnamon_stick"),
 I("chopped San Marzano tomatoes, with their liquid",1,"can (28 oz)",794,"whole_tomatoes"),
 I("cumin",0.5,"tsp",1,"cumin"),
 I("coriander",0.25,"tsp",0.45,"coriander"),
 I("cayenne pepper",0.125,"tsp",0.25,"cayenne")],[
 ("Cook the garlic and ginger","Warm {0} in a large saucepan over medium heat. Add {1} and {2} and cook, stirring often, until fragrant, about 1 minute.",60),
 ("Bring to a boil","Add {3} and cook for 30 seconds. Add {4}, {5}, {6} and {7} and bring to a boil.",30),
 ("Simmer","Lower the heat and simmer until the flavour has developed to your liking, about 30 minutes.",1800),
 ("Finish","Remove the cinnamon stick before using.",0)],
 yu="cups",src="The Encyclopedia of Mediterranean",page=504)

add("chermoula-sauce","Chermoula Sauce","appendix",5,5,10,"jar",[
 I("saffron threads",1,"tbsp",2,"saffron"),
 I("water, for the saffron",0.25,"cup",59,"water"),
 I("mayonnaise",4,"cup",880,"mayo"),
 I("ras el hanout (p. 505)",1,"tbsp",6,"ras_el_hanout"),
 I("berbere seasoning",1,"tbsp",6,"berbere"),
 I("za'atar (p. 501)",2,"tbsp",12,"zaatar"),
 I("sumac",1,"tbsp",7,"sumac"),
 I("chopped fresh herbs (tarragon, parsley, chives and cilantro)",2,"cup",60,"herbs_mixed"),
 I("dried oregano",1,"tbsp",3,"oregano"),
 I("kosher salt",1,"tbsp",9,"salt"),
 I("black pepper",1,"tbsp",7,"black_pepper")],[
 ("Bloom the saffron","Put {0} in {1} and let it bloom. Lift out the saffron and save the liquid for another use, such as a tomato sauce.",0),
 ("Mix","Stir the saffron and {2}, {3}, {4}, {5}, {6}, {7}, {8}, {9} and {10} together in a large bowl until thoroughly combined. Use right away or refrigerate in an airtight container.",0)],
 notes="Ras el hanout (p. 505) and za'atar (p. 501) are in the Appendix.",
 yu="cups",src="The Encyclopedia of Mediterranean",page=504)

add("green-zhug","Green Zhug","appendix",40,10,10,"jar",[
 I("jalapeño chile peppers, stems and seeds removed, roughly chopped",4,"",56,"chile_fresh"),
 I("fresh parsley",2,"cup",120,"parsley"),
 I("fresh cilantro",0.25,"cup",4,"cilantro"),
 I("fresh mint leaves",6,"",1,"mint"),
 I("onion, quartered",1,"",110,"onion"),
 I("garlic cloves",5,"",15,"garlic"),
 I("lemon, juiced",1,"",45,"lemon_juice"),
 I("kosher salt",1,"tbsp",9,"salt"),
 I("extra-virgin olive oil",0.5,"cup",108,"olive_oil")],[
 ("Pulse","Pulse {0}, {1}, {2}, {3}, {4}, {5} and {6} in a food processor until combined.",0),
 ("Emulsify","Add {7}. With the processor on high, slowly pour in {8} and blitz until emulsified, adding water as needed to get the texture you want. Use right away or refrigerate.",0)],
 notes="Makes about 2½ cups.",yu="tbsp",src="The Encyclopedia of Mediterranean",page=500)

add("tahini-sauce-book","Tahini Sauce","appendix",12,10,10,"jar",[
 I("tahini paste",5,"oz",142,"tahini"),
 I("water",0.5,"cup",118,"water"),
 I("garlic cloves",3,"",9,"garlic"),
 I("kosher salt",1,"tsp",3,"salt"),
 I("lemon, juiced",1,"",45,"lemon_juice"),
 I("pinch of cumin",None,"",0.3,"cumin")],[
 ("Combine","Pulse {0} and {1} in a food processor to combine. Let sit for 30 seconds.",30),
 ("Blend","Add {2}, {3}, {4} and the cumin. Blitz on high for 2–3 minutes, until creamy and smooth. Use right away or refrigerate.",150)],
 notes="Makes about ¾ cup.",yu="tbsp",src="The Encyclopedia of Mediterranean",page=500)

add("zaatar","Za'atar","appendix",18,5,5,"jar",[
 I("cumin",1,"tbsp",6,"cumin"),
 I("sumac",1,"tbsp",7,"sumac"),
 I("dried thyme",1,"tbsp",3,"thyme_dried"),
 I("hemp seeds",2,"tsp",6,"hemp_seeds"),
 I("crushed toasted sunflower seeds",2,"tsp",6,"sunflower_seeds"),
 I("sesame seeds",2,"tbsp",18,"sesame_seeds"),
 I("kosher salt",2,"tbsp",18,"salt"),
 I("black pepper",1,"tbsp",7,"black_pepper"),
 I("chopped fresh oregano",2,"tbsp",4,"oregano_fresh"),
 I("chopped fresh basil",2,"tbsp",4,"basil"),
 I("chopped fresh parsley",2,"tbsp",8,"parsley"),
 I("garlic powder",1,"tbsp",9,"garlic_powder"),
 I("onion powder",1,"tbsp",7,"onion_powder")],[
 ("Mix","Stir everything together in a large bowl until thoroughly combined. Use right away or store in an airtight container.",0)],
 yu="tbsp",src="The Encyclopedia of Mediterranean",page=501)

add("salsa-verde","Salsa Verde","appendix",16,5,5,"jar",[
 I("fresh parsley",1,"cup",60,"parsley"),
 I("garlic clove",1,"",3,"garlic"),
 I("fresh lemon juice",1,"tbsp",15,"lemon_juice"),
 I("chopped fresh rosemary",1,"tbsp",2,"rosemary"),
 I("kosher salt",1,"tsp",3,"salt"),
 I("strip of lemon zest",1,"",1,"lemon_zest"),
 I("capers, drained",1,"tbsp",9,"capers"),
 I("red pepper flakes",0.5,"tsp",1,"cayenne"),
 I("black pepper, to taste",None,"",0.5,"black_pepper"),
 I("extra-virgin olive oil",0.25,"cup",54,"olive_oil")],[
 ("Blend","Blitz everything except the olive oil in a food processor until nearly smooth, scraping down the bowl as needed.",0),
 ("Emulsify","With the processor running, slowly drizzle in {9} and blitz until emulsified.",0),
 ("Store","If not using right away, refrigerate, then let it come to room temperature before serving.",0)],
 notes="Makes about 1 cup.",yu="tbsp",src="The Encyclopedia of Mediterranean",page=505)

add("ras-el-hanout","Ras el Hanout","appendix",9,5,5,"jar",[
 I("turmeric",1,"tsp",3,"turmeric"),
 I("ground ginger",1,"tsp",1.8,"ginger_ground"),
 I("cumin",1,"tsp",2.1,"cumin"),
 I("cinnamon",0.75,"tsp",2,"cinnamon"),
 I("black pepper",1,"tsp",2.3,"black_pepper"),
 I("coriander",0.5,"tsp",0.9,"coriander"),
 I("cayenne pepper",0.5,"tsp",0.9,"cayenne"),
 I("allspice",0.5,"tsp",1,"allspice"),
 I("freshly grated nutmeg",0.5,"tsp",1.1,"nutmeg"),
 I("ground cloves",0.25,"tsp",0.5,"cloves"),
 I("fine sea salt",1,"tsp",6,"salt")],[
 ("Mix","Stir everything together in a bowl. Use right away or store in an airtight container.",0)],
 yu="tsp",src="The Encyclopedia of Mediterranean",page=505)

add("shakshuka-book","Shakshuka","entrees",4,30,60,"skillet",[
 I("extra-virgin olive oil",2,"tbsp",27,"olive_oil"),
 I("onion, chopped",1,"",110,"onion"),
 I("green bell peppers, stems and seeds removed, chopped",2,"",240,"bell_pepper"),
 I("garlic cloves, minced",2,"",6,"garlic"),
 I("coriander",1,"tsp",1.8,"coriander"),
 I("sweet paprika",1,"tsp",2.3,"paprika"),
 I("cumin",0.5,"tsp",1,"cumin"),
 I("turmeric",1,"tsp",3,"turmeric"),
 I("pinch of red pepper flakes",None,"",0.2,"cayenne"),
 I("tomato paste",2,"tbsp",32,"tomato_paste"),
 I("ripe tomatoes, chopped",5,"",615,"tomato"),
 I("salt and pepper, to taste",None,"",3,"salt"),
 I("eggs",6,"",300,"egg"),
 I("crumbled feta cheese",1,"cup",150,"feta"),
 I("chopped fresh parsley, for garnish",0.25,"cup",15,"parsley"),
 I("chopped fresh mint, for garnish",0.25,"cup",5,"mint")],[
 ("Soften the vegetables","Warm {0} in a large cast-iron skillet over medium heat. Add {1} and cook, stirring occasionally, until softened, about 5 minutes. Add {2} and cook, stirring occasionally, until softened, about 5 minutes.",600),
 ("Add the spices and tomatoes","Add {3}, {4}, {5}, {6}, {7}, the red pepper flakes and {9} and cook, stirring constantly, for 1 minute. Add {10} and bring to a boil. Lower the heat, cover and simmer for 15 minutes.",960),
 ("Reduce","Uncover and cook until the sauce has reduced slightly, about 5 minutes.",300),
 ("Add the eggs","Season with salt and pepper. Use the back of a wooden spoon to make a well for each egg. Crack {12} into the wells and sprinkle {13} over the top.",0),
 ("Cook","Lower the heat to a simmer, cover and cook until the egg whites are set, 6–8 minutes. Garnish with {14} and {15}.",420)],
 src="The Encyclopedia of Mediterranean",page=100)

add("spaghetti-allo-scoglio","Spaghetti allo Scoglio","entrees",4,60,120,"bowl",[
 I("extra-virgin olive oil, divided",0.25,"cup",54,"olive_oil"),
 I("garlic cloves",2,"",6,"garlic"),
 I("clams, rinsed well",2,"lb",907,"clams",ng=136),
 I("mussels, rinsed well and debearded",2,"lb",907,"mussels",ng=225),
 I("squid, cleaned (see p. 199) and cut into rings",10,"oz",283,"squid"),
 I("salt, to taste",None,"",3,"salt"),
 I("vegetable stock",1,"cup",240,"veg_broth"),
 I("cherry tomatoes, halved",1,"cup",150,"cherry_tomatoes"),
 I("shrimp, deveined",10,"oz",283,"shrimp",ng=170),
 I("spaghetti",1,"lb",454,"spaghetti"),
 I("fresh parsley, chopped, for garnish",None,"",4,"parsley")],[
 ("Flavour the oil","Warm half of {0} in a large skillet over medium heat. Add 1 garlic clove and cook, stirring occasionally, for 2 minutes.",120),
 ("Steam the shellfish","Add {2} and {3}, raise the heat to medium-high and cover. Cook until most have opened, about 5 minutes.",300),
 ("Pick the meat","Throw out any that stay closed. Lift out the rest, take the meat out of most of the shells and set it aside, keeping some in their shells for garnish. Strain the liquid in the pan and set it aside.",0),
 ("Cook the squid","Add the remaining olive oil and warm it over medium heat. Cook the other garlic clove, stirring occasionally, for 2 minutes. Add {4}, season lightly with salt and cook for 2 minutes.",240),
 ("Add the stock and tomatoes","Add {6} and cook until it has evaporated. Remove and discard the garlic, add {7} and cook for 5 minutes.",300),
 ("Cook the shrimp","Add {8} and cook until pink, 2–3 minutes. Peel the shrimp, pressing on the heads to release their juices, and keep the juices.",180),
 ("Combine","Return the shrimp, their juices, the mussels and the clams to the sauce. Season with salt and take off the heat.",0),
 ("Cook the pasta","Bring a large saucepan of water to a boil, salt it, return to a full boil and add {9}. Cook until very al dente, drain and add to the skillet.",0),
 ("Finish","Toss the pasta and sauce over medium-high heat, gradually adding the saved shellfish liquid, until the pasta is al dente. Garnish with parsley and the shellfish in their shells.",0)],
 notes="Made without wine: the book uses 1 cup dry white wine in step 5. Cleaning squid: p. 199.",
 src="The Encyclopedia of Mediterranean",page=101)

add("pasta-e-patate","Pasta e Patate","entrees",4,15,60,"pot",[
 I("lard, diced",2,"oz",57,"lard"),
 I("extra-virgin olive oil",2,"tbsp",27,"olive_oil"),
 I("medium white onion, finely diced",0.5,"",55,"onion"),
 I("large carrot, peeled and finely diced",1,"",72,"carrot"),
 I("celery stalk, finely diced",1,"",40,"celery"),
 I("cherry tomatoes, diced",1,"cup",150,"cherry_tomatoes"),
 I("potatoes, peeled and diced",1.5,"lb",680,"potato"),
 I("vegetable stock (see p. 484)",2,"cup",480,"veg_broth"),
 I("Parmesan rinds",2,"",60,"parmesan",ng=10),
 I("water",1.5,"cup",360,"water"),
 I("short-format pasta",6,"oz",170,"pasta_short"),
 I("kosher salt, to taste",None,"",3,"salt"),
 I("provola cheese, cubed",5,"oz",142,"provolone",opt=True)],[
 ("Soften the vegetables","Put {0} and {1} in a medium saucepan and warm over low heat. Add {2}, {3}, {4} and {5} and cook, stirring occasionally, until softened, about 6 minutes.",360),
 ("Add the potatoes","Add {6} and cook, stirring occasionally, for 6 minutes.",360),
 ("Simmer","Add {7}, raise the heat to medium and bring to a boil. Lower the heat, cover and cook until the potatoes are tender, about 40 minutes, stirring gently now and then.",2400),
 ("Cook the pasta","Add {8}, {9} and {10}, raise the heat to medium and cook until the pasta is al dente. If there is too much liquid, raise the heat to reduce it to how you like it.",0),
 ("Season","Remove and discard the Parmesan rinds, season with salt and take the pan off the heat.",0),
 ("Finish","Stir in {12}, if using.",0)],
 src="The Encyclopedia of Mediterranean",page=104)

add("cicelievitati","Cicelievitati","entrees",4,60,180,"bowl",[
 I("all-purpose flour",17.6,"oz",500,"flour"),
 I("packet active dry yeast",1,"",7,"yeast"),
 I("eggs",2,"",100,"egg"),
 I("pinches fine sea salt, plus more to taste",2,"",1,"salt"),
 I("water",1,"cup",240,"water"),
 I("semolina flour, as needed",None,"",20,"semolina"),
 I("tomato sauce (see p. 504) or ragù napoletano (see p. 206)",2,"cup",500,"tomato_sauce"),
 I("pecorino cheese, grated",2,"oz",57,"pecorino")],[
 ("Make the dough","Put {0}, {1} and {2} in the bowl of a stand mixer fitted with the dough hook and mix until combined. Add the salt and mix until it's worked in, then add {4} 1 tablespoon at a time. Keep mixing until it comes together as a dry dough.",0),
 ("Let it rise","Cover the bowl with plastic wrap and let the dough rise until doubled in size, about 1½ hours.",5400),
 ("Shape","Dust a work surface with {5}, put the dough on it and tear off a small piece. Roll it into a 3-inch-long stick about as thick as a ballpoint pen. Repeat with the rest of the dough.",0),
 ("Cook the pasta","Bring water to a boil in a large saucepan. Salt it, return to a full boil and add the pasta. Cook until it's like properly cooked gnocchi, light and slightly chewy.",0),
 ("Serve","Drain the pasta and put it in a serving dish. Top with {6} and {7}.",0)],
 src="The Encyclopedia of Mediterranean",page=105)

# ---------- composite ingredients (per 100 g, from the Appendix recipes) ----------
def composite(parts):
    tot=[0.0]*30; g=sum(w for _,w in parts)
    for k,w in parts:
        for j in range(30): tot[j]+=T[k][j]*w/100
    return [x*100/g for x in tot]
T["tzatziki"]=composite([("greek_yogurt",240),("cucumber",150),("garlic",3),("dill",2),("lemon_juice",15),("olive_oil",4.5),("salt",1.5)])
T["tahini_sauce"]=composite([("tahini",60),("lemon_juice",30),("garlic",3),("salt",1.5),("water",45)])
T["white_beans"]=[114,7.3,0.3,0.07,0.03,0.12,0.05,0.07,0,21,4.8,0.3,250,454,73,2.95,67,113,1,0,0,0,0.6,2.4,0.1,0.04,0.12,0.1,81,0]
T["pepper_onion"]=composite([("bell_pepper",160),("onion",70)])
F.update({"pepper_onion":["fodmap"],"tzatziki":["dairy"],"tahini_sauce":["sesame"],"white_beans":["legume","fodmap"]})

add("greek-chicken-lemon-potatoes","Sheet-Pan Greek Chicken & Lemon Potatoes","lunches",2,15,50,"skillet",[
 I("Yukon Gold potatoes, cut into wedges",1,"lb",454,"potato"),
 I("olive oil, divided",2,"tbsp",27,"olive_oil"),
 I("paprika",1,"tsp",2.3,"paprika"),
 I("dried oregano, divided",1.5,"tsp",1.5,"oregano"),
 I("salt, divided",1,"tsp",6,"salt"),
 I("boneless skinless chicken thighs, cut into 1½-inch pieces",0.75,"lb",340,"chicken_thigh"),
 I("lemon juice, divided",3,"tbsp",45,"lemon_juice"),
 I("garlic cloves, minced",3,"",9,"garlic"),
 I("black pepper",0.25,"tsp",0.6,"black_pepper"),
 I("red onion, cut into wedges",1,"",150,"onion"),
 I("cherry tomatoes",1,"cup",150,"cherry_tomatoes"),
 I("tzatziki (see Appendix)",0.5,"cup",120,"tzatziki"),
 I("feta, crumbled",2,"tbsp",19,"feta")],[
 ("Heat the oven","Heat the oven to 425°F (220°C).",0),
 ("Roast the potatoes","Toss {0} with half of the {1}, {2}, half of the {3} and half of the {4}. Spread on a rimmed baking sheet, cut sides down. Roast 20 minutes.",1200),
 ("Season the chicken","While the potatoes roast, toss {5} with the rest of the oil, two-thirds of the {6}, {7}, {8} and the rest of the oregano and salt.",0),
 ("Roast together","Flip the potatoes and push them to the edges. Add the chicken, {9} and {10} to the middle. Roast 20–25 minutes, until the chicken reaches 165°F and the potatoes are crisp and golden.",1320),
 ("Finish","Drizzle with the rest of the lemon juice. Top with {12} and serve with {11}.",0)],
 notes="Keeps 3 days in the fridge. Store the sauce separately. Reheat in the oven or air fryer to keep the potatoes crisp. For fries, cut the potatoes into ½-inch sticks instead of wedges. Tzatziki and lemon tahini sauce are in the Appendix.")

CHICKPEAS=lambda n="canned chickpeas, drained, rinsed and patted dry": I(n,1,"can (15 oz)",240,"chickpeas")
WHITE=lambda: I("canned white beans (cannellini), drained and rinsed",1,"can (15 oz)",240,"white_beans")
VEG_BROTH=lambda q,g: I("vegetable broth",q,"cup",g,"veg_broth")
TAHINI=lambda q,g: I("lemon tahini sauce (see Appendix)",q,"cup",g,"tahini_sauce")

VARS={
"cicelievitati":[
 dict(k="easy",label="Easy",active=10,total=20,repl={0:I("store-bought potato gnocchi",1,"lb",454,"gnocchi"),1:None,2:None,4:None,5:None},steps={
  0:("Heat the sauce","Warm {6} in a small saucepan over low heat.",0),
  1:None,2:None,
  3:("Cook the gnocchi","Bring water to a boil in a large saucepan. Salt it, return to a full boil and add {0}. Cook until they float, 2–3 minutes.",180),
  4:("Serve","Drain the gnocchi and put them in a serving dish. Top with the sauce and {7}.",0)})],
"shakshuka-book":[
 dict(k="easy",label="Easy",active=15,total=40,repl={1:None,2:I("frozen pepper & onion blend",3,"cup",340,"pepper_onion"),10:I("canned diced tomatoes, undrained",1,"can (28 oz)",794,"diced_tomatoes")},steps={
  0:("Soften the vegetables","Warm {0} in a large cast-iron skillet over medium heat. Add {2} straight from frozen and cook, stirring occasionally, until softened and most of the moisture is gone, about 8 minutes.",480)})],
"spaghetti-allo-scoglio":[
 dict(k="easy",label="Easy",active=20,total=30,repl={2:None,3:None,4:I("frozen seafood mix (squid, mussels, shrimp, scallops), thawed",1.5,"lb",680,"seafood_mix"),8:None},steps={
  0:("Flavour the oil","Warm {0} in a large skillet over medium heat. Add {1} and cook, stirring occasionally, for 2 minutes.",120),
  1:None,2:None,
  3:("Cook the seafood","Add {4}, season lightly with salt and cook for 3 minutes.",180),
  4:("Add the stock and tomatoes","Add {6} and simmer until mostly evaporated. Remove and discard the garlic, add {7} and cook for 5 minutes.",300),
  5:None,6:None,
  7:("Cook the pasta","Bring a large saucepan of water to a boil, salt it and cook {9} until very al dente. Save ½ cup of the pasta water, then drain and add the pasta to the skillet.",0),
  8:("Finish","Toss over medium-high heat, adding splashes of the pasta water, until the pasta is al dente. Garnish with parsley.",0)})],
"spaghetti-alla-puttanesca":[
 dict(k="easy",label="Easy",active=10,total=20,repl={0:I("canned diced tomatoes, undrained",1,"can (14.5 oz)",411,"diced_tomatoes")},steps={0:None,
  3:("Simmer","Add {0} and half of the parsley and simmer, stirring occasionally, until slightly thickened, about 10 minutes.",600)})],
"stuffed-mackerel":[
 dict(k="easy",label="Easy",title="Salmon with Pepper & Olive Stuffing",active=15,total=30,repl={11:I("salmon fillets (about 6 oz each)",2,"",340,"salmon")},steps={
  2:("Top the fish","Coat a baking sheet with the remaining olive oil. Lay {11} on it, season with salt and pepper and press the stuffing on top.",0),
  3:("Roast","Roast until the salmon flakes easily, 10–12 minutes.",660),
  4:("Serve","Serve with the braised green beans.",0)})],
"risi-e-bisi":[
 dict(k="easy",label="Easy",active=15,total=35,repl={6:I("chicken stock, warmed",3.5,"cup",830,"chicken_broth")},steps={
  3:("Simmer","Add {6} and bring to a boil. Cover, lower the heat and simmer, stirring once or twice, until the rice is tender, about 18 minutes.",1080)})],
"seared-shrimp-skewers":[
 dict(k="easy",label="Easy",active=15,total=30,repl={},steps={
  1:("Marinate","Toss {8} with the marinade in a glass bowl and let sit for 15 minutes.",900),
  2:("Sear","Warm a cast-iron skillet over medium-high heat. Cook the shrimp in a single layer until pink and just browned, 1–2 minutes per side.",240)})],
"cauliflower-cakes":[
 dict(k="easy",label="Easy",active=20,total=40,repl={
  0:I("frozen cauliflower florets",1,"lb",454,"cauliflower_frozen"),
  1:I("extra-virgin olive oil",2,"tbsp",27,"olive_oil")},steps={
  0:("Cook the cauliflower","Microwave {0} in a covered glass bowl until very tender, 5–6 minutes. Drain well and pat dry, then toss with {2}, {3}, {4}, {5} and {6}.",360),
  1:("Mash","Mash until smooth and let cool for 5 minutes.",300),
  3:("Shape and chill","Divide the mixture into 4 pieces and shape each into a ½-inch-thick patty. Freeze on a plate for 10 minutes.",600),
  4:("Fry","Warm {1} in a large skillet over medium heat. Cook the patties until golden brown on both sides, about 10 minutes. Serve right away.",600)})],
"roasted-garlic-aioli":[
 dict(k="easy",label="Easy",active=5,total=35,repl={
  1:I("mayonnaise",0.5,"cup",110,"mayo"),
  3:None,
  5:I("olive oil, for drizzling",1,"tsp",4.5,"olive_oil")},steps={
  0:("Prep the garlic","Heat the oven to 350°F. Cut ½ inch off the top of {0}. Set it on a piece of foil, drizzle with {5} and season with salt.",0),
  2:("Mix","Mash the garlic, then stir in {1} and {4}. Season with salt and pepper.",0)})],
"smoked-egg-aioli":[
 dict(k="easy",label="Easy",active=10,total=10,repl={1:I("smoked paprika",0.5,"tsp",1.2,"smoked_paprika")},steps={
  0:None,1:None,
  2:("Rest","Put {0} and {2} in a bowl, gently break the yolks and let sit for 5 minutes.",300),
  3:("Emulsify","Add {3} and {1}. Slowly drizzle in {4} while beating with an electric mixer or immersion blender until thick and creamy. Use right away or refrigerate.",0)})],
"pasta-ragu-di-polpo":[
 dict(k="easy",label="Easy",active=25,total=35,repl={0:I("frozen seafood mix or squid rings, thawed and patted dry",1.5,"lb",680,"seafood_mix")},steps={
  0:None,
  2:("Add the stock","Add {5} and simmer until mostly evaporated, about 2 minutes.",120),
  3:("Simmer","Remove and discard the garlic. Add {6} and {7} and season with salt. Simmer until thickened, about 15 minutes. Stir in {0} and cook until heated through, 3–4 minutes.",1140),
  6:("Serve","Top each portion with some parsley.",0)})],
"orecchiette-cime-di-rapa":[
 dict(k="easy",label="Easy",active=15,total=25,repl={1:I("frozen turnip greens, thawed and squeezed dry",2,"lb",907,"greens")},steps={
  0:None,
  4:("Add the greens","Add {1} to the garlic mixture and cook over medium heat for 4–5 minutes, tossing to combine.",270)}),
 dict(k="vegan",label="Vegan",repl={5:None},steps={
  1:("Flavour the oil","Warm {2} in a large, deep skillet over medium heat. Add {3} and {4} and cook, stirring often, for 2 minutes. Take off the heat.",120)})],
"braised-pork-horiatiki-skordalia":[
 dict(k="easy",label="Easy",active=25,total=45,repl={
  1:I("pork tenderloin, cut into 1-inch cubes",2,"lb",907,"pork_tenderloin"),
  11:I("chicken stock",1,"cup",240,"chicken_broth")},steps={
  0:("Brown the pork","Warm 1 tablespoon of the olive oil in a large, deep skillet over medium-high heat. Season {1} with salt and pepper and brown it, 6–8 minutes. Set aside on a plate.",480),
  3:("Simmer","Simmer uncovered until the pork is cooked through and the sauce has thickened, about 15 minutes.",900)})],
"tiella-barese":[
 dict(k="easy",label="Easy",active=25,total=90,repl={
  0:I("extra-virgin olive oil, divided",4,"tbsp",54,"olive_oil"),
  1:I("frozen cooked mussel meat or seafood mix, thawed",1,"lb",454,"seafood_mix")},steps={
  0:None,1:None,
  3:("Add the seafood","Scatter {1} over the top.",0),
  4:("Add the rice","Cover with {8}, filling the gaps. Season with salt and pepper and drizzle with the remaining olive oil.",0)})],
"chicken-bstilla":[
 dict(k="easy",label="Easy",active=25,total=60,repl={
  0:I("olive oil",1,"tbsp",13.5,"olive_oil"),
  7:None,
  8:I("rotisserie chicken, shredded",3,"cup",420,"rotisserie"),
  15:I("refrigerated pie crust",1,"",200,"pie_crust")},steps={
  0:("Soften the onions","Warm {0} in a large skillet over medium heat. Add {1} and {2} and cook, stirring occasionally, until starting to soften, about 5 minutes.",300),
  1:("Add the spices","Add {3}, {4}, {5} and {6} and cook, stirring, about 1 minute.",60),
  2:("Add the eggs","Lower the heat to low, pour in {9} and cook, stirring gently, until just set, 2–3 minutes. Take off the heat and fold in {8}, {10} and {11}.",180),
  3:None,
  5:("Grease the dish","Brush a 9-inch pie plate with oil.",0),
  7:("Top","Lay {15} over the filling, tuck the edges in and cut a few slits in the top.",0),
  8:("Bake","Mix the remaining confectioners' sugar and cinnamon and sprinkle over the top. Bake until golden, 30–35 minutes. Let cool briefly before serving.",2100)})],
"sarde-a-beccafico":[
 dict(k="easy",label="Easy",active=15,total=35,repl={10:I("cans boneless sardines in olive oil, drained",4,"",340,"sardines_canned")},steps={
  2:("Layer","Arrange {10} in a single layer in the baking dish and spread the filling over them.",0),
  4:("Bake","Bake until the crumbs are golden and the sardines are hot, about 15 minutes.",900)})],
"spaghetti-al-tonno":[
 dict(k="easy",label="Easy",total=30,repl={9:None},steps={
  2:("Simmer","Partly cover and simmer, stirring now and then, until thickened, about 15 minutes.",900)})],
"scurdijata":[
 dict(k="easy",label="Easy",active=15,total=25,repl={
  4:I("cans chickpeas, drained and rinsed",3,"",720,"chickpeas"),
  5:I("frozen turnip or collard greens, thawed and squeezed dry",2,"lb",907,"greens")},steps={})],
"pampanella-molisana":[
 dict(k="easy",label="Easy",active=15,total=35,repl={6:I("olive oil",1,"tbsp",13.5,"olive_oil")},steps={
  0:("Mix the rub","Heat the oven to 425°F. Stir together {0}, {1}, {2} and salt in a bowl.",0),
  1:("Season","Pat {4} dry and rub the seasoning all over it.",0),
  2:("Sear","Heat {6} in an oven-safe skillet over medium-high heat. Brown the pork on all sides, about 5 minutes.",300),
  3:("Roast","Drizzle with {5} and roast until the middle reaches 145°F, 15–20 minutes.",1200),
  4:("Rest","Let rest 5 minutes, then slice.",300)})],
"spaghetti-alla-nerano":[
 dict(k="easy",label="Easy",repl={0:I("extra-virgin olive oil, for the zucchini",2,"tbsp",27,"olive_oil")},steps={
  0:("Brown the zucchini","Heat {0} in a large skillet over medium-high heat. Cook {2} in a single layer, turning once, until golden, 8–10 minutes. Season with salt and set aside.",600),
  2:("Make the garlic oil","Warm {1} in the same skillet over medium heat. Cook {5} for 2 minutes, then remove the garlic.",120)})],
"frittata-di-zucchine":[
 dict(k="easy",label="Easy",active=15,total=25,repl={0:I("extra-virgin olive oil, divided",3,"tbsp",40,"olive_oil")},steps={
  0:("Soften the onions","Heat the broiler. Warm most of {0} in a 10-inch oven-safe skillet over medium heat. Add {1} and cook, stirring occasionally, until translucent, about 3 minutes.",180),
  1:("Cook the zucchini","Add {2} and cook, stirring occasionally, until tender, about 10 minutes.",600),
  2:("Mix the eggs","Whisk {3} in a bowl with salt and pepper, then whisk in {5}, {6} and {7}.",0),
  3:("Cook","Drizzle the remaining oil around the pan and pour the eggs over the vegetables. Cook over medium-low heat without stirring until the edges are set, 6–8 minutes.",480),
  4:("Finish under the broiler","Broil until the top is set and golden, 2–4 minutes. Slide onto a plate and cut into wedges.",180)})],
"pasta-con-mollica-pepe-rosso":[
 dict(k="easy",label="Easy",total=20,repl={3:I("plain dry bread crumbs",1,"cup",108,"breadcrumbs")},steps={
  0:("Cook the pasta","Bring a large pot of water to a boil, salt it and cook {5} until al dente.",600),
  1:("Toast the bread crumbs","Meanwhile, warm a quarter of {0} in a large skillet over medium heat. Toast {3}, stirring, until golden, 2–3 minutes. Tip into a bowl.",150),
  2:("Make the garlic oil","Add the rest of the oil and {1} to the same skillet and cook, stirring, for 2 minutes. Stir in cayenne to taste and take off the heat.",120),
  3:("Toss","Drain the pasta, add it to the skillet and toss with the garlic oil. Top with the bread crumbs and serve.",0),
  4:None}),],
"green-lentil-carrot-quinoa-bowl":[
 dict(k="vegan",label="Vegan",repl={10:I("plain unsweetened soy yogurt",0.5,"cup",122,"soy_yogurt")},steps={})],
"corn-broccoli-fried-rice":[
 dict(k="vegan",label="Vegan",title="Corn & Broccoli Fried Rice with Tofu",repl={3:I("firm tofu, crumbled",7,"oz",198,"tofu")},steps={
  2:("Cook the tofu","Push the vegetables to one side. Add {3} to the empty side and cook 3 minutes, stirring, then mix into the vegetables.",180)})],
"crispy-tofu-veg-quinoa-peanut":[
 dict(k="vegan",label="Vegan",repl={10:I("maple syrup",1,"tsp",7,"maple_syrup")},steps={})],
"chicken-tagine-couscous":[
 dict(k="vegan",label="Vegan",title="Chickpea Tagine with Warm Couscous Salad",repl={
  1:I("extra chickpeas, drained and rinsed",2,"cans (14 oz)",480,"chickpeas"),
  12:I("vegetable stock, for deglazing",0.5,"cup",120,"veg_broth"),
  13:I("vegetable stock",2,"cup",480,"veg_broth"),
  15:I("maple syrup",1,"tbsp",20,"maple_syrup")},steps={
  0:None,
  1:("Soften the onion","Warm {0} in a Dutch oven over medium heat. Add {3} and cook, stirring occasionally, until softened, about 5 minutes. Add {4}, {5}, {6}, {7}, {8}, {9}, {10} and {11} and cook, stirring constantly, for 1 minute.",300),
  3:("Simmer","Add {13}, {14}, {15}, {16}, {1} and {17} and bring to a simmer. Cover and cook until the carrot is tender, about 10 minutes. Season with salt and pepper.",600),
  4:None}),
 dict(k="easy",label="Easy",active=15,total=30,repl={
  1:I("boneless skinless chicken thighs, cut into bite-size pieces",2,"lb",907,"chicken_thigh"),
  12:None},steps={
  0:("Brown the chicken","Warm {0} in a large pot over medium-high heat. Season {1} with salt and pepper and cook until browned, about 5 minutes.",300),
  1:("Add the onion and spices","Add {3} and cook until softened, about 5 minutes. Add {4}, {5}, {6}, {7}, {8}, {9}, {10} and {11} and stir for 1 minute.",360),
  2:None,
  3:("Simmer","Add {13}, {14}, {15}, {16} and {17}, scraping up the browned bits. Simmer uncovered until the chicken is cooked through and the carrot is tender, 12–15 minutes.",900),
  4:None})],
"greek-chicken-lemon-potatoes":[
 dict(k="vegetarian",label="Vegetarian",title="Sheet-Pan Greek Chickpeas & Lemon Potatoes",repl={5:CHICKPEAS()},steps={
  2:("Season the chickpeas","While the potatoes roast, toss {5} with the rest of the oil, two-thirds of the {6}, {7}, {8} and the rest of the oregano and salt.",0),
  3:("Roast together","Flip the potatoes and push them to the edges. Add the chickpeas, {9} and {10} to the middle. Roast 20–25 minutes, until the chickpeas are crisp at the edges and the potatoes are golden.",1320)}),
 dict(k="vegan",label="Vegan",title="Sheet-Pan Greek Chickpeas & Lemon Potatoes",repl={5:CHICKPEAS(),11:TAHINI(0.5,138),12:None},steps={
  2:("Season the chickpeas","While the potatoes roast, toss {5} with the rest of the oil, two-thirds of the {6}, {7}, {8} and the rest of the oregano and salt.",0),
  3:("Roast together","Flip the potatoes and push them to the edges. Add the chickpeas, {9} and {10} to the middle. Roast 20–25 minutes, until the chickpeas are crisp at the edges and the potatoes are golden.",1320),
  4:("Finish","Drizzle with the rest of the lemon juice and serve with {11}.",0)})],
"lemon-chicken-chickpeas":[
 dict(k="vegan",label="Vegan",title="Lemon White Beans with Chickpeas & Spinach",repl={0:WHITE(),5:VEG_BROTH(0.5,120)},steps={
  0:None,1:None,
  2:("Cook the aromatics","Heat {1} in a large skillet over medium heat. Add {2} and cook until soft, 4–5 minutes. Add {3}, {8}, {9}, {10} and {11} and cook 1 minute.",300),
  3:("Simmer","Add {0}, {4} and {5}. Simmer 8 minutes, mashing a few beans against the pan to thicken it.",480)})],
"greek-chicken-pitas":[
 dict(k="vegetarian",label="Vegetarian",title="Greek Chickpea Pitas",repl={0:CHICKPEAS()},steps={
  0:("Season","Toss {0} with {1}, {2}, {3}, {4}, {5} and {6}.",0),
  1:("Crisp the chickpeas","Cook in a skillet over medium-high heat, shaking the pan now and then, until crisp in spots, 8–10 minutes.",540),
  3:("Assemble","Warm {10}. Fill with the chickpeas, the remaining cucumber, {11}, {12} and the sauce.",0)}),
 dict(k="vegan",label="Vegan",title="Greek Chickpea Pitas",repl={0:CHICKPEAS(),7:TAHINI(0.33,90)},steps={
  0:("Season","Toss {0} with {1}, {2}, {3}, {4}, {5} and {6}.",0),
  1:("Crisp the chickpeas","Cook in a skillet over medium-high heat, shaking the pan now and then, until crisp in spots, 8–10 minutes.",540),
  2:("Make the sauce","Stir half of the {8} and {9} into {7}.",0),
  3:("Assemble","Warm {10}. Fill with the chickpeas, the remaining cucumber, {11}, {12} and the sauce.",0)})],
"turkey-zucchini-orzo":[
 dict(k="vegetarian",label="Vegetarian",title="Chickpea & Zucchini Orzo",repl={1:CHICKPEAS("canned chickpeas, drained and rinsed"),9:VEG_BROTH(1.5,360)},steps={
  0:("Cook the vegetables","Heat {0} in a deep skillet over medium heat. Add {4}, {5}, {2} and {3}. Cook 5 minutes.",300),
  1:("Add the garlic and chickpeas","Add {6}, {7} and {1}. Cook 2 minutes.",120)}),
 dict(k="vegan",label="Vegan",title="Chickpea & Zucchini Orzo",repl={1:CHICKPEAS("canned chickpeas, drained and rinsed"),9:VEG_BROTH(1.5,360),12:None},steps={
  0:("Cook the vegetables","Heat {0} in a deep skillet over medium heat. Add {4}, {5}, {2} and {3}. Cook 5 minutes.",300),
  1:("Add the garlic and chickpeas","Add {6}, {7} and {1}. Cook 2 minutes.",120),
  3:("Finish","Stir in {10} until wilted, then {11}.",0)})],
"lemon-chicken-orzo-soup":[
 dict(k="vegan",label="Vegan",title="Lemon White Bean Orzo Soup",repl={5:VEG_BROTH(4,960),6:WHITE()},steps={
  1:("Simmer","Add {5}. Bring to a simmer and cook 10 minutes.",600),
  2:None,
  3:("Cook the orzo","Add {7} and {6}. Simmer until the orzo is tender, about 9 minutes.",540),
  4:("Finish","Stir in {8}, {9}, {10} and {11}.",0)})],
"chickpea-sweet-potato-pitas":[
 dict(k="vegan",label="Vegan",repl={7:TAHINI(0.33,90)},steps={
  2:("Make the sauce","Stir {8} and {9} into {7}.",0)})],
"red-lentil-pumpkin-soup":[
 dict(k="vegan",label="Vegan",title="Spiced Red Lentil & Pumpkin Soup",repl={12:None},steps={
  4:("Finish","Stir in {11}. Taste and adjust salt. Top each bowl with a pinch of {13}.",0)})],
"sesame-ginger-stir-fry":[
 dict(k="vegan",label="Vegan (tofu)",title="Sesame Ginger Tofu Stir-Fry over Rice",repl={5:I("maple syrup",1,"tbsp",20,"maple_syrup"),12:I("extra-firm tofu, pressed and cut into cubes",7,"oz",200,"tofu")},steps={
  2:("Crisp the tofu","Heat half of the {11} in a large pan or wok over medium-high heat. Add {12} and cook, turning now and then, until golden on most sides, 8–10 minutes. Move to a plate.",540),
  3:("Stir-fry the vegetables","Turn the heat to high and add the rest of the oil. Add {0} straight from frozen. Stir-fry 4–5 minutes, until most of the moisture has cooked off and the edges start to brown. Add {9} and cook 1 minute.",300),
  4:("Add the sauce","Return the tofu to the pan. Stir the sauce, pour it over everything and toss to coat. It thickens in 30–60 seconds. Take off the heat.",60)})],
"crispy-chickpea-carrot-bowl":[
 dict(k="vegan",label="Vegan",repl={16:I("maple syrup",0.5,"tsp",3.5,"maple_syrup")},steps={}),
 dict(k="peanut",label="Peanut",title="Crispy Chickpea & Roasted Carrot Bowl with Peanut-Lemon Dressing",repl={
  10:I("creamy peanut butter",3,"tbsp",48,"peanut_butter"),
  15:I("crushed red pepper",0.25,"tsp",0.5,"cayenne",opt=True),
  16:I("honey",1,"tsp",7,"honey"),
  17:I("soy sauce",1,"tbsp",16,"soy_sauce")},steps={
  3:("Make the dressing","Whisk {10}, {11}, {17}, {16} and {13}. Add {12} a little at a time, whisking, until pourable. It thickens before it loosens. Season with salt.",0),
  4:("Assemble","Divide the quinoa between two bowls. Top with the chickpeas, carrots and {14}. Drizzle with the dressing and finish with {15}.",0)})],
"lentil-grain-bowl-yogurt-peppers":[
 dict(k="vegan",label="Vegan",repl={10:I("plain unsweetened soy yogurt",0.5,"cup",122,"soy_yogurt")},steps={})],
"baked-maple-doughnuts":[
 dict(k="bacon",label="Maple bacon",title="Baked Maple Bacon Doughnuts",repl={16:I("slices cooked bacon, crumbled",3,"",24,"bacon")},steps={
  6:("Glaze","Whisk {12}, {13}, {14} and {15} until smooth. Dip the top of each doughnut in the glaze, set on the rack and sprinkle with {16}. Let the glaze set, about 15 minutes.",900)})],
"maple-bacon-doughnuts":[
 dict(k="vegetarian",label="Vegetarian",title="Homemade Maple Doughnuts",repl={15:None},steps={
  8:("Ice","Dip each warm doughnut into the icing and set it back on the rack. The icing thickens quickly, so rewarm it over low heat as needed. It sets in about 30 minutes.",1800)})],
}

CZ={
 "lemon-chicken-chickpeas":["greek"],"salmon-tomatoes-olives":["greek"],"shakshuka-feta":["north-african","israeli"],
 "turkey-zucchini-orzo":["greek"],"chickpea-sweet-potato-pitas":["middle-eastern"],"greek-chicken-pitas":["greek"],
 "red-lentil-pumpkin-soup":["turkish"],"lemon-chicken-orzo-soup":["greek"],"lemon-garlic-hummus":["lebanese"],
 "lemon-oregano-potatoes":["greek"],"garlic-green-beans-almonds":["french"],"honey-roasted-pears":["greek"],
 "lemon-olive-oil-cake":["italian"],"shawarma-spice-blend":["middle-eastern"],"lemon-tahini-sauce":["middle-eastern"],
 "tzatziki":["greek"],"apple-cider-spice-muffins":["new-england"],"maple-bacon-doughnuts":["american"],
 "healthy-berry-streusel-bars":["american"],"greek-chicken-lemon-potatoes":["greek"],"baked-maple-doughnuts":["american"],
 "fig-date-tahini-smoothie":["middle-eastern"],"pomegranate-berry-smoothie":["middle-eastern"],
 "sesame-ginger-stir-fry":["chinese"],"crispy-chickpea-carrot-bowl":["middle-eastern"],"lentil-grain-bowl-yogurt-peppers":["middle-eastern"],"spaghetti-alla-nerano":["italian"],"chicken-tagine-couscous":["north-african"],"garlic-lime-calamari":["greek"],"spinach-fennel-apple-trout":["french"],"frittata-di-zucchine":["italian"],"sarde-a-beccafico":["italian"],"spaghetti-al-tonno":["italian"],"scurdijata":["italian"],"chicken-bstilla":["north-african"],"braised-pork-horiatiki-skordalia":["greek"],"tiella-barese":["italian"],"stuffed-mackerel":["italian"],"risi-e-bisi":["italian"],"toasted-pasta-crab":["spanish"],"ratatouille-poached-eggs":["french"],"gnocchi-alla-sorrentina":["italian"],"gnocchi-di-patate":["italian"],"shakshuka-book":["north-african"],"pasta-e-patate":["italian"],"cicelievitati":["italian"],"spaghetti-allo-scoglio":["italian"],"green-zhug":["israeli"],"tahini-sauce-book":["middle-eastern"],"zaatar":["middle-eastern"],"salsa-verde":["italian"],"ras-el-hanout":["north-african"],"spaghetti-alla-puttanesca":["italian"],"salmon-dill-yogurt-sweet-potatoes":["greek"],"greek-pork-rice-bowls":["greek"],"spinach-feta-orzo-chickpeas":["greek"],"pasta-ragu-di-polpo":["italian"],"orecchiette-cime-di-rapa":["italian"],"pampanella-molisana":["italian"],"pasta-con-mollica-pepe-rosso":["italian"],"coconut-curry-lentils-rice":["indian"],"green-lentil-carrot-quinoa-bowl":["middle-eastern"],"corn-broccoli-fried-rice":["chinese"],"crispy-tofu-veg-quinoa-peanut":["asian"],
}

import re
def build(rec_ing, rec_steps, serves):
    tot=[0.0]*30
    for ing in rec_ing:
        if ing.get("opt"): continue
        for j in range(30): tot[j]+=T[ing["k"]][j]*(ing["ng"] if ing.get("ng") is not None else ing["g"])/100
    nut={K[j]: round(tot[j]/serves,3) for j in range(30)}
    ings=[dict(n=i["n"],q=i["q"],u=i["u"],g=i["g"],k=i["k"],f=F.get(i["k"],[]),**({"o":1} if i.get("opt") else {})) for i in rec_ing]
    return nut,ings

out = []
for r in R:
    nut,ings=build(r["ing"],r["steps"],r["serves"])
    steps = [dict(t=t,x=x,s=s) for t,x,s in r["steps"]]
    doc=dict(id=r["id"],title=r["title"],cat=r["cat"],serves=r["serves"],yu=r["yu"],active=r["active"],total=r["total"],
        icon=r["icon"],src=r["src"],page=r.get("page"),med=r["med"],tags=[],ing=ings,steps=steps,notes=r["notes"],nut=nut,photo=None,**({"url":r["url"]} if r["url"] else {}),**({"default":r["default"]} if r["default"] else {}))
    if CZ.get(r["id"]): doc["cz"]=CZ[r["id"]]
    vs=[]
    for v in VARS.get(r["id"],[]):
        new=list(r["ing"])
        for ix,rep in sorted(v["repl"].items()):
            if ix>=len(new): new.append(rep)
            else: new[ix]=rep
        remap={}; kept=[]
        for ix,ing in enumerate(new):
            if ing is not None: remap[ix]=len(kept); kept.append(ing)
        vsteps=[]
        allsteps=list(r["steps"])+[v["steps"][k] for k in sorted(v["steps"]) if k>=len(r["steps"])]
        for ix,st in enumerate(allsteps):
            st=v["steps"].get(ix,st) if ix in v["steps"] else st
            if st is None: continue
            t,x,sec=st
            def sub(m):
                o=int(m.group(1))
                if o not in remap: raise SystemExit(f"{r['id']}/{v['k']}: step '{t}' uses removed ingredient {o}")
                return "{%d}"%remap[o]
            vsteps.append(dict(t=t,x=re.sub(r"\{(\d+)\}",sub,x),s=sec))
        vnut,vings=build(kept,None,r["serves"])
        vd=dict(k=v["k"],label=v["label"],ing=vings,steps=vsteps,nut=vnut)
        if v.get("title"): vd["title"]=v["title"]
        if v.get("notes") is not None: vd["notes"]=v["notes"]
        for tk in ("active","total"):
            if v.get(tk): vd[tk]=v[tk]
        vs.append(vd)
    if vs: doc["vars"]=vs
    out.append(doc)
import os
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","recipes.json"),"w"),indent=0)
import sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from prices import table, AISLES
PT=table()
used={i["k"] for r in out for v in [r]+r.get("vars",[]) for i in v["ing"]}-{"water"}
missing=used-set(PT)
assert not missing, missing
json.dump(dict(updated="December 2026",aisles=AISLES,items={k:PT[k] for k in sorted(used)}),open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","prices.json"),"w"),indent=0)
def cost(ing,serves): return sum(PT[i["k"]]["usd"]*i["g"]/PT[i["k"]]["g"] for i in ing if i["k"] in PT and not i.get("o"))/serves
for r in out: print(f'${cost(r["ing"],r["serves"]):.2f}/serving  {r["title"]}')
for o in out:
    print(o["title"], round(o["nut"]["kcal"]), "kcal", round(o["nut"]["prot"],1),"P")
    for v in o.get("vars",[]): print("   ->",v["label"],v.get("title",""),round(v["nut"]["kcal"]),"kcal",round(v["nut"]["prot"],1),"P")
