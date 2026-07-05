import requests

BASE_URL = "https://world.openfoodfacts.org/api/v0/product/"


def get_product_by_barcode(barcode):
    url = f"{BASE_URL}{barcode}.json"

    headers = {
        "User-Agent": "InventoryManagementSystem/1.0 (student project)"
    }

    try:
        response = requests.get(url, headers=headers, timeout=10)

        if response.status_code != 200:
            return None

        data = response.json()

        if data.get("status") != 1:
            return None

        product = data.get("product", {})

        return {
            "barcode": barcode,
            "product_name": product.get("product_name"),
            "brand": product.get("brands"),
            "ingredients": product.get("ingredients_text"),
            "categories": product.get("categories"),
            "nutrition_grade": product.get("nutrition_grades"),
            "countries": product.get("countries"),
            "image": product.get("image_url")
        }

    except requests.exceptions.RequestException:
        return None

    except ValueError:
        return None