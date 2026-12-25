def validate_product(product):

    missing_fields = []
    warnings = []

    # Check basic product information
    if not product.get("name"):
        missing_fields.append("Product name")

    if not product.get("brand"):
        missing_fields.append("Brand")

    if not product.get("quantity"):
        missing_fields.append("Product quantity")

    # Check ingredient information
    if not product.get("ingredients"):
        missing_fields.append("Ingredient list")

    # Check nutritional information
    nutrition = product.get("nutrition") or {}

    nutrition_fields = {
        "Calories": ["energy-kcal_100g", "energy-kcal_value"],
        "Protein": ["proteins_100g"],
        "Carbohydrates": ["carbohydrates_100g"],
        "Sugar": ["sugars_100g"],
        "Fat": ["fat_100g"],
        "Saturated fat": ["saturated-fat_100g"],
        "Fibre": ["fiber_100g"],
        "Sodium": ["sodium_100g"]
    }

    missing_nutrition = []

    for nutrient, possible_keys in nutrition_fields.items():

        available = any(
            nutrition.get(key) is not None
            for key in possible_keys
        )

        if not available:
            missing_nutrition.append(nutrient)

    if missing_nutrition:
        warnings.append(
            "Missing nutritional values: "
            + ", ".join(missing_nutrition)
        )

    if not product.get("allergens"):
        warnings.append("Allergen information is unavailable.")

    # Calculate data completeness
    total_fields = 4 + len(nutrition_fields)

    available_fields = (
        total_fields
        - len(missing_fields)
        - len(missing_nutrition)
    )

    completeness = round(
        (available_fields / total_fields) * 100
    )

    return {
        "completeness_percentage": completeness,
        "missing_fields": missing_fields,
        "missing_nutrition": missing_nutrition,
        "warnings": warnings,
        "is_complete": (
            len(missing_fields) == 0
            and len(missing_nutrition) == 0
        )
    }