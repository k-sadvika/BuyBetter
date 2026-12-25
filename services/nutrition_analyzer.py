def analyze_nutrition(nutrition):
    """
    Analyse available nutrition values per 100g of product.
    Missing values do not stop the analysis.
    """

    required_fields = [
        "calories",
        "protein",
        "total_sugar",
        "saturated_fat",
        "sodium",
    ]

    nutrition_values = {}
    missing_fields = []
    invalid_fields = []

    for field in required_fields:
        value = nutrition.get(field)

        if value is None:
            missing_fields.append(field)
            continue

        try:
            value = float(value)
        except (ValueError, TypeError):
            invalid_fields.append(field)
            continue

        if value < 0:
            invalid_fields.append(field)
            continue

        nutrition_values[field] = value

    flags = []

    if nutrition_values.get("total_sugar") is not None:
        if nutrition_values["total_sugar"] > 22.5:
            flags.append("High total sugar")

    if nutrition_values.get("saturated_fat") is not None:
        if nutrition_values["saturated_fat"] > 5:
            flags.append("High saturated fat")

    if nutrition_values.get("sodium") is not None:
        if nutrition_values["sodium"] > 600:
            flags.append("High sodium")

    if nutrition_values.get("protein") is not None:
        if nutrition_values["protein"] < 5:
            flags.append("Low protein")

    return {
        "nutrition_values": nutrition_values,
        "flags": flags,
        "missing_fields": missing_fields,
        "invalid_fields": invalid_fields,
        "summary": (
            "Some nutrition values need attention."
            if flags
            else "No configured nutrition flags detected."
        ),
    }