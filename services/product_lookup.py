import requests

API_URL = "https://world.openfoodfacts.org/api/v2/product/{}.json"

HEADERS = {
    "User-Agent": "BuyBetter/1.0 (College Portfolio Project)"
}


def get_product_by_barcode(barcode):

    barcode = str(barcode).strip()

    if not barcode.isdigit():
        return {
            "success": False,
            "message": "Please enter a valid numeric barcode."
        }

    try:
        response = requests.get(
            API_URL.format(barcode),
            headers=HEADERS,
            params={
                "fields": (
                    "product_name,brands,quantity,"
                    "ingredients_text,ingredients,"
                    "nutriments,allergens,image_url"
                )
            },
            timeout=15
        )

        response.raise_for_status()
        data = response.json()

        if data.get("status") != 1:
            return {
                "success": False,
                "message": "Product not found in Open Food Facts."
            }

        product = data.get("product", {})

        return {
            "success": True,
            "data": {
                "barcode": barcode,
                "name": product.get("product_name"),
                "brand": product.get("brands"),
                "quantity": product.get("quantity"),
                "ingredients": product.get("ingredients_text"),
                "nutrition": product.get("nutriments", {}),
                "allergens": product.get("allergens"),
                "image": product.get("image_url"),
                "source": "Open Food Facts"
            }
        }

    except requests.exceptions.Timeout:
        return {
            "success": False,
            "message": "The product database took too long to respond."
        }

    except requests.exceptions.RequestException:
        return {
            "success": False,
            "message": "Unable to connect to the product database."
        }

    except ValueError:
        return {
            "success": False,
            "message": "The product database returned an invalid response."
        }
def search_products_by_name(product_name, page_size=10):

    product_name = str(product_name).strip()

    if not product_name:
        return {
            "success": False,
            "message": "Please enter a product name."
        }

    search_url = "https://world.openfoodfacts.net/cgi/search.pl"

    try:
        response = requests.get(
            search_url,
            headers=HEADERS,
            params={
                "search_terms": product_name,
                "search_simple": 1,
                "action": "process",
                "json": 1,
                "page_size": page_size,
                "fields": (
                    "code,product_name,brands,quantity,"
                    "ingredients_text,nutriments,allergens,image_url"
                )
            },
            timeout=20
        )

        response.raise_for_status()
        data = response.json()

        products = []

        for product in data.get("products", []):

            products.append({
                "barcode": product.get("code"),
                "name": product.get("product_name"),
                "brand": product.get("brands"),
                "quantity": product.get("quantity"),
                "ingredients": product.get("ingredients_text"),
                "nutrition": product.get("nutriments", {}),
                "allergens": product.get("allergens"),
                "image": product.get("image_url"),
                "source": "Open Food Facts"
            })

        if not products:
            return {
                "success": False,
                "message": "No matching products were found."
            }

        return {
            "success": True,
            "data": products
        }

    except requests.exceptions.Timeout:
        return {
            "success": False,
            "message": "The product database took too long to respond."
        }

    except requests.exceptions.RequestException:
        return {
            "success": False,
            "message": "Unable to connect to the product database."
        }

    except ValueError:
        return {
            "success": False,
            "message": "The product database returned an invalid response."
        }