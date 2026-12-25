from services.ingredient_analyzer import split_ingredients


def compare_products(products):
    """
    Compare two food products using their available
    ingredient and nutritional information.
    No price comparison or health scoring.
    """

    if len(products) != 2:
        return {"error": "Please provide exactly two products."}

    results = []

    for product in products:

        name = product.get("name") or "Unnamed product"
        brand = product.get("brand") or "Unknown brand"

        ingredients = product.get("ingredients") or ""
        nutrition = product.get("nutrition") or {}

        if not isinstance(nutrition, dict):
            nutrition = {}

        if not isinstance(ingredients, str):
            ingredients = ""

        ingredient_list = [
            ingredient.strip()
            for ingredient in split_ingredients(ingredients)
            if ingredient.strip()
        ]

        results.append({
            "name": name,
            "brand": brand,
            "ingredients": ingredient_list,
            "ingredient_count": len(ingredient_list),
            "nutrition": nutrition
        })

    ingredient_sets = [
        {ingredient.lower() for ingredient in product["ingredients"]}
        for product in results
    ]

    common_ingredients = ingredient_sets[0] & ingredient_sets[1]

    ingredient_differences = {}

    for product, ingredient_set in zip(results, ingredient_sets):
        ingredient_differences[
            f"{product['brand']} - {product['name']}"
        ] = sorted(ingredient_set - common_ingredients)

    return {
        "comparison": results,
        "common_ingredients": sorted(common_ingredients),
        "ingredient_differences": ingredient_differences
    }