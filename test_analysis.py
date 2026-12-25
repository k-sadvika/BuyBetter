from services.ingredient_analyzer import analyze_ingredients
from services.nutrition_analyzer import analyze_nutrition
from services.product_comparator import compare_products

# Test 1: Ingredient analysis
print("\nINGREDIENT ANALYSIS")
print(analyze_ingredients(
    "Oats, sugar, cocoa powder, salt, sunflower oil"
))

# Test 2: Nutrition analysis
print("\nNUTRITION ANALYSIS")
nutrition = {
    "calories": 450,
    "protein": 12,
    "total_sugar": 18,
    "saturated_fat": 4,
    "sodium": 350
}
print(analyze_nutrition(nutrition.copy()))

# Test 3: Product comparison
products = [
    {
        "name": "Product A",
        "price": 120,
        "weight_g": 200,
        "nutrition": nutrition.copy(),
        "ingredients": "Oats, sugar, cocoa powder"
    },
    {
        "name": "Product B",
        "price": 150,
        "weight_g": 250,
        "nutrition": {
            "calories": 400,
            "protein": 16,
            "total_sugar": 8,
            "saturated_fat": 2,
            "sodium": 250
        },
        "ingredients": "Oats, nuts, cocoa powder"
    }
]

print("\nPRODUCT COMPARISON")
print(compare_products(products))