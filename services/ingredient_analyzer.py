import re


# --------------------------------------------------
# INGREDIENT REFERENCE DATABASE
# --------------------------------------------------

INGREDIENT_DATABASE = {
    "wheat flour": {
        "aliases": ["atta"],
        "categories": ["Flour"],
        "allergens": ["Wheat"],
    },
    "refined wheat flour": {
        "aliases": ["maida"],
        "categories": ["Refined flour"],
        "allergens": ["Wheat"],
    },
    "corn flour": {
        "aliases": ["maize flour"],
        "categories": ["Flour"],
        "allergens": [],
    },
    "corn starch": {
        "aliases": ["cornstarch"],
        "categories": ["Starch"],
        "allergens": [],
    },
        "oats": {
        "aliases": ["rolled oats", "oatmeal"],
        "categories": ["Cereal ingredient"],
        "allergens": [],
    },
    "yeast extract": {
        "aliases": [],
        "categories": ["Flavouring ingredient"],
        "allergens": [],
    },
    "malt extract": {
        "aliases": [],
        "categories": ["Malt ingredient"],
        "allergens": [],
    },
    "potato starch": {
        "aliases": [],
        "categories": ["Starch"],
        "allergens": [],
    },
        "wheat starch": {
        "aliases": [],
        "categories": ["Starch"],
        "allergens": ["Wheat"],
    },
    "rapeseed oil": {
        "aliases": ["canola oil"],
        "categories": ["Vegetable oil"],
        "allergens": [],
    },
    "ammonium carbonates": {
        "aliases": ["ammonium carbonate"],
        "categories": ["Raising agent"],
        "allergens": [],
    },
    "potassium carbonates": {
        "aliases": ["potassium carbonate"],
        "categories": ["Raising agent"],
        "allergens": [],
    },
    "sodium carbonates": {
        "aliases": ["sodium carbonate"],
        "categories": ["Raising agent"],
        "allergens": [],
    },
    "natural flavouring": {
        "aliases": ["natural flavoring", "natural flavour"],
        "categories": ["Flavouring agent"],
        "allergens": [],
    },
    "rice flour": {
        "aliases": [],
        "categories": ["Flour"],
        "allergens": [],
    },
    "gram flour": {
        "aliases": ["besan"],
        "categories": ["Flour"],
        "allergens": [],
    },
    "sugar": {
        "aliases": ["sucrose"],
        "categories": ["Sweetener"],
        "allergens": [],
        "flags": ["Added sugar"],
    },
    "glucose": {
        "aliases": ["dextrose"],
        "categories": ["Sweetener"],
        "allergens": [],
        "flags": ["Added sugar"],
    },
    "fructose": {
        "aliases": [],
        "categories": ["Sweetener"],
        "allergens": [],
        "flags": ["Added sugar"],
    },
    "maltodextrin": {
        "aliases": [],
        "categories": ["Carbohydrate"],
        "allergens": [],
    },
        "xylitol": {
        "aliases": [],
        "ins": ["967"],
        "categories": [
            "Sweetener",
            "Humectant",
            "Stabiliser",
            "Emulsifier",
            "Thickener",
        ],
        "allergens": [],
    },
    "potassium lactate": {
        "aliases": [],
        "ins": ["326"],
       "categories": ["Acidity regulator", "Antioxidant", "Synergist"],
        "allergens": [],
    },
    "starch acetate": {
        "aliases": ["acetylated starch"],
        "ins": ["1420"],
        "categories": ["Stabiliser", "Thickener"],
        "allergens": [],
    },
        "maltitol": {
        "aliases": [],
        "ins": ["965(i)"],
       "categories": ["Sweetener", "Stabiliser", "Emulsifier"],
        "allergens": [],
    },
    "sorbitol": {
        "aliases": [],
        "ins": ["420(i)"],
        "categories": [
            "Bulking agent",
            "Humectant",
            "Sequestrant",
            "Stabiliser",
            "Sweetener",
            "Thickener",
        ],
        "allergens": [],
    },
    "sodium citrate": {
        "aliases": ["trisodium citrate"],
        "ins": ["331(iii)"],
        "categories": [
            "Acidity regulator",
            "Emulsifier",
            "Sequestrant",
            "Stabiliser",
        ],
        "allergens": [],
    },
        "salt": {
        "aliases": ["sodium chloride"],
        "categories": ["Salt"],
        "allergens": [],
    },
    "vegetable oil": {
    "aliases": ["vegetable oils"],
    "ins": [],
    "categories": ["Vegetable oil"],
    "allergens": [],
    },
    "palm oil": {
        "aliases": [],
        "categories": ["Vegetable oil"],
        "allergens": [],
    },
    "sunflower oil": {
        "aliases": [],
        "categories": ["Vegetable oil"],
        "allergens": [],
    },
    "soybean oil": {
        "aliases": ["soya oil"],
        "categories": ["Vegetable oil"],
        "allergens": ["Soy"],
    },
    "milk powder": {
        "aliases": ["dried milk", "milk solids"],
        "categories": ["Dairy ingredient"],
        "allergens": ["Milk"],
    },
            "hazelnuts": {
            "aliases": ["hazelnut"],
            "categories": ["Nut"],
            "allergens": ["Tree nuts"],
        },
                "cocoa": {
            "aliases": ["cocoa powder", "fat-reduced cocoa"],
            "categories": ["Cocoa ingredient"],
            "allergens": [],
        },
        "vanillin": {
            "aliases": ["vanilla flavour"],
            "categories": ["Flavouring agent"],
            "allergens": [],
        },
    "whey": {
        "aliases": ["whey powder", "whey solids"],
        "categories": ["Dairy protein"],
        "allergens": ["Milk"],
    },
    "casein": {
        "aliases": ["casein protein"],
        "categories": ["Dairy protein"],
        "allergens": ["Milk"],
    },
    "lecithin": {
    "aliases": ["soy lecithin", "soya lecithin", "lecithins"],
    "ins": ["322"],
    "categories": ["Emulsifier"],
    "allergens": ["Soy"],
},
    "sodium benzoate": {
        "aliases": ["benzoate of soda"],
        "ins": ["211"],
        "categories": ["Preservative"],
        "allergens": [],
    },
    "potassium sorbate": {
        "aliases": [],
        "ins": ["202"],
        "categories": ["Preservative"],
        "allergens": [],
    },
    "calcium propionate": {
        "aliases": [],
        "ins": ["282"],
        "categories": ["Preservative"],
        "allergens": [],
    },
    "sulphur dioxide": {
        "aliases": ["sulfur dioxide"],
        "ins": ["220"],
        "categories": ["Preservative"],
        "allergens": ["Sulphites"],
    },
    "sodium metabisulphite": {
        "aliases": ["sodium metabisulfite"],
        "ins": ["223"],
        "categories": ["Preservative"],
        "allergens": ["Sulphites"],
    },
    "tartrazine": {
        "aliases": [],
        "ins": ["102"],
        "categories": ["Colour"],
        "allergens": [],
    },
    "sunset yellow": {
        "aliases": ["sunset yellow fcf"],
        "ins": ["110"],
        "categories": ["Colour"],
        "allergens": [],
    },
    "citric acid": {
        "aliases": [],
        "ins": ["330"],
        "categories": ["Acidity regulator"],
        "allergens": [],
    },
    "sodium hydroxide": {
        "aliases": ["caustic soda"],
        "ins": ["524"],
        "categories": ["Acidity regulator"],
        "allergens": [],
    },
    "malic acid": {
        "aliases": [],
        "ins": ["296"],
        "categories": ["Acidity regulator"],
        "allergens": [],
    },
    "ascorbic acid": {
        "aliases": ["vitamin c"],
        "ins": ["300"],
        "categories": ["Antioxidant"],
        "allergens": [],
    },
    "bha": {
        "aliases": ["butylated hydroxyanisole"],
        "ins": ["320"],
        "categories": ["Antioxidant"],
        "allergens": [],
    },
    "bht": {
        "aliases": ["butylated hydroxytoluene"],
        "ins": ["321"],
        "categories": ["Antioxidant"],
        "allergens": [],
    },
    "pectin": {
        "aliases": [],
        "ins": ["440"],
        "categories": ["Thickener", "Gelling agent"],
        "allergens": [],
    },
    "guar gum": {
        "aliases": [],
        "ins": ["412"],
        "categories": ["Thickener", "Stabiliser"],
        "allergens": [],
    },
    "xanthan gum": {
        "aliases": [],
        "ins": ["415"],
        "categories": ["Thickener", "Stabiliser"],
        "allergens": [],
    },
    "carrageenan": {
        "aliases": [],
        "ins": ["407"],
        "categories": ["Thickener", "Stabiliser"],
        "allergens": [],
    },
    "mono and diglycerides": {
        "aliases": [
            "mono- and diglycerides",
            "mono diglycerides",
        ],
        "ins": ["471"],
        "categories": ["Emulsifier"],
        "allergens": [],
    },
    "sodium bicarbonate": {
        "aliases": ["baking soda"],
        "ins": ["500(ii)"],
        "categories": ["Raising agent"],
        "allergens": [],
    },
    "baking powder": {
        "aliases": [],
        "ins": [],
        "categories": ["Raising agent"],
        "allergens": [],
    },
    "silicon dioxide": {
        "aliases": [],
        "ins": ["551"],
        "categories": ["Anti-caking agent"],
        "allergens": [],
    },
    "raising agents": {
    "aliases": ["raising agent"],
    "ins": [],
    "categories": ["Raising agent"],
    "allergens": [],
},
    "emulsifiers": {
    "aliases": ["emulsifier"],
    "ins": [],
    "categories": ["Emulsifier"],
    "allergens": [],
},
    "acidity regulators": {
    "aliases": ["acidity regulator"],
    "ins": [],
    "categories": ["Acidity regulator"],
    "allergens": [],
},
    "flavourings": {
    "aliases": ["flavouring", "flavorings", "flavoring"],
    "ins": [],
    "categories": ["Flavouring agent"],
    "allergens": [],
},
    "monosodium glutamate": {
        "aliases": ["msg"],
        "ins": ["621"],
        "categories": ["Flavour enhancer"],
        "allergens": [],
    },
    "disodium inosinate": {
        "aliases": [],
        "ins": ["631"],
        "categories": ["Flavour enhancer"],
        "allergens": [],
    },
    "acesulfame potassium": {
        "aliases": ["acesulfame k"],
        "ins": ["950"],
        "categories": ["Sweetener"],
        "allergens": [],
    },
    "aspartame": {
        "aliases": [],
        "ins": ["951"],
        "categories": ["Sweetener"],
        "allergens": [],
    },
    "sucralose": {
        "aliases": [],
        "ins": ["955"],
        "categories": ["Sweetener"],
        "allergens": [],
    },
    "saccharin": {
        "aliases": [],
        "ins": ["954"],
        "categories": ["Sweetener"],
        "allergens": [],
    },
}


# --------------------------------------------------
# ALLERGEN REFERENCE
# --------------------------------------------------

ALLERGEN_KEYWORDS = {
    "Wheat": [
        "wheat",
        "wheat flour",
        "maida",
        "atta",
        "wheat gluten",
    ],
    "Milk": [
        "milk",
        "milk powder",
        "milk solids",
        "whey",
        "casein",
        "lactose",
    ],
    "Soy": [
        "soy",
        "soya",
        "soybean",
    ],
    "Peanuts": [
        "peanut",
        "groundnut",
    ],
    "Tree nuts": [
        "almond",
        "cashew",
        "walnut",
        "pistachio",
        "hazelnut",
    ],
    "Egg": [
        "egg",
        "egg powder",
        "egg white",
        "egg yolk",
        "albumin",
    ],
    "Fish": [
        "fish",
        "fish protein",
    ],
    "Crustaceans": [
        "shrimp",
        "prawn",
        "crab",
        "lobster",
    ],
    "Sesame": [
        "sesame",
        "tahini",
    ],
    "Mustard": [
        "mustard",
    ],
    "Sulphites": [
        "sulphur dioxide",
        "sulfur dioxide",
        "sodium metabisulphite",
        "sodium metabisulfite",
    ],
}


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def normalize_text(text):
    text = text.lower().strip()
    text = text.replace("-", " ")
    text = re.sub(r"\s+", " ", text)
    return text


def split_ingredients(text):
    ingredients = []
    current = []
    depth = 0

    for index, char in enumerate(text):
        if char == "(":
            depth += 1

        elif char == ")" and depth > 0:
            depth -= 1

        if (
            char in [",", ";"]
            and depth == 0
            and not (
                char == ","
                and index > 0
                and index + 1 < len(text)
                and text[index - 1].isdigit()
                and text[index + 1].isdigit()
            )
        ):
            ingredient = "".join(current).strip()

            if ingredient:
                ingredients.append(ingredient)

            current = []

        else:
            current.append(char)

    ingredient = "".join(current).strip()

    if ingredient:
        ingredients.append(ingredient)

    # Attach detached parenthetical groups to their preceding
    # functional ingredient descriptions.
    grouped_labels = (
        "agents",
        "emulsifiers",
        "acidity regulators",
        "flavourings",
        "flavorings",
    )

    merged = []

    for ingredient in ingredients:
        if (
            ingredient.startswith("(")
            and ingredient.endswith(")")
            and merged
            and merged[-1].lower().endswith(grouped_labels)
        ):
            merged[-1] += " " + ingredient
        else:
            merged.append(ingredient)

    return merged

def match_ins_code(text):
    match = re.search(
        r"(?<!\d)(\d{3,4}(?:\([ivx]+\))?)(?![a-z0-9])",
        text,
        re.IGNORECASE
    )

    if match:
        return match.group(1).lower()

    return None
def classify_ingredient(ingredient):
    original_name = ingredient.strip()
    normalized = normalize_text(original_name)
    main_name = normalized.split("(", 1)[0].strip()
    sub_ingredients = []
    percentage = None

    if (
    "(" in original_name
    and ")" in original_name
    and not re.search(r"\d{3,4}\([ivx]+\)", original_name, re.IGNORECASE)
):
        sub_text = original_name.split("(", 1)[1].rsplit(")", 1)[0].strip()

        percentage_match = re.fullmatch(
            r"(\d+(?:[.,]\d+)?)\s*%",
            sub_text
        )

        if percentage_match:
            percentage = float(
                percentage_match.group(1).replace(",", ".")
            )

        elif not re.fullmatch(
            r"INS\s*[-:]?\s*\d{3,4}(?:\([ivx]+\))?",
            sub_text,
            re.IGNORECASE
        ):
            sub_ingredients = split_ingredients(sub_text)
    result = {
        "name": original_name,
        "percentage": percentage,
        "categories": [],
        "ins_code": None,
        "flags": [],
       "allergens": [],
       "sub_ingredients": sub_ingredients,
       "sub_ingredient_details": [
       classify_ingredient(item) for item in sub_ingredients
],
"identified": False,
    }

    detected_ins = match_ins_code(normalized)
    database_match = False

    for standard_name, details in INGREDIENT_DATABASE.items():

        names = [standard_name] + details.get("aliases", [])

        name_match = any(
            re.search(
                r"(?<!\w)" + re.escape(normalize_text(name)) + r"(?!\w)",
                main_name
            )
            for name in names
        )

        ins_match = (
            detected_ins is not None
            and detected_ins in [
                code.lower() for code in details.get("ins", [])
            ]
        )

        if name_match or ins_match:
            result["categories"] = details["categories"].copy()
            result["allergens"] = details.get("allergens", []).copy()
            result["flags"] = details.get("flags", []).copy()
            result["ins_code"] = (
                detected_ins
                if ins_match
                else (
                    details["ins"][0]
                    if details.get("ins")
                    else None
                )
            )
            result["identified"] = True
            database_match = True
            break

    # Check all allergen keywords, even after a database match.
    for allergen, keywords in ALLERGEN_KEYWORDS.items():

        for keyword in keywords:
            pattern = (
                r"(?<!\w)"
                + re.escape(normalize_text(keyword))
                + r"(?!\w)"
            )

            if re.search(pattern, normalized):
                if allergen not in result["allergens"]:
                    result["allergens"].append(allergen)

                result["identified"] = True

    if result["allergens"]:
        if not database_match:
            result["categories"] = ["Other ingredient"]

        if "Contains allergen" not in result["flags"]:
         result["flags"].append("Contains allergen")

    if not result["identified"]:
        result["categories"] = ["Unidentified"]
        result["flags"] = ["Unidentified"]

    return result

# --------------------------------------------------
# MAIN ANALYSIS FUNCTION
# --------------------------------------------------

def analyze_ingredients(ingredient_text):

    if not ingredient_text or not ingredient_text.strip():
        return {"error": "Please provide an ingredient list."}

    ingredients = split_ingredients(ingredient_text)

    classified = [
        classify_ingredient(ingredient)
        for ingredient in ingredients
    ]

    identified_count = sum(
        item["identified"] for item in classified
    )

    unidentified_count = (
        len(classified) - identified_count
    )

    sugar = find_ingredients(
        ingredient_text,
        SUGAR_INGREDIENTS
    )

    salt = find_ingredients(
        ingredient_text,
        SALT_INGREDIENTS
    )

    additive_categories = {
        "Preservative",
        "Emulsifier",
        "Acidity regulator",
        "Antioxidant",
        "Thickener",
        "Stabiliser",
        "Raising agent",
        "Colour",
        "Sweetener",
        "Flavour enhancer",
        "Anti-caking agent",
        "Gelling agent",
        "Humectant",
        "Bulking agent",
        "Sequestrant",
        "Synergist",
    }

    additives = []

    def collect_additives(items):
        for item in items:
            if (
                item["identified"]
                and not item.get("sub_ingredient_details")
                and item["name"].lower().strip() not in SUGAR_INGREDIENTS
                and any(
                    category in additive_categories
                    for category in item["categories"]
                )
            ):
                if item["name"] not in additives:
                    additives.append(item["name"])

            collect_additives(item.get("sub_ingredient_details", []))
    collect_additives(classified)
    return {
        "ingredient_details": classified,
        "total_ingredients": len(classified),
        "identified_count": identified_count,
        "unidentified_count": unidentified_count,
        "added_sugar_indicators": sugar,
        "salt_related_ingredients": salt,
        "identified_additives": additives,
    }


# --------------------------------------------------
# EXISTING DETECTION LISTS
# --------------------------------------------------

SUGAR_INGREDIENTS = [
    "sugar",
    "sucrose",
    "glucose",
    "fructose",
    "dextrose",
    "maltose",
    "corn syrup",
    "high fructose corn syrup",
    "invert sugar",
    "honey",
    "jaggery",
]

SALT_INGREDIENTS = [
    "salt",
    "sodium chloride",
    "sodium bicarbonate",
    "monosodium glutamate",
]


def find_ingredients(text, ingredient_list):

    text = text.lower()
    found = []

    for ingredient in ingredient_list:
        pattern = r"\b" + re.escape(ingredient) + r"\b"

        if re.search(pattern, text):
            found.append(ingredient)

    return found