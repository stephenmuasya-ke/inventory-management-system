from flask import Flask, jsonify, request
from data import inventory
from openfoodfacts import get_product_by_barcode

app = Flask(__name__)


@app.route("/")
def home():
    return jsonify({
        "message": "Welcome to the Inventory Management API",
        "status": "Running"
    })


@app.route("/inventory", methods=["GET"])
def get_inventory():
    return jsonify(inventory), 200


@app.route("/inventory/<int:item_id>", methods=["GET"])
def get_inventory_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            return jsonify(item), 200

    return jsonify({"error": "Item not found"}), 404


@app.route("/inventory", methods=["POST"])
def add_inventory_item():
    data = request.get_json()

    if not data:
        return jsonify({"error": "No data provided"}), 400

    required_fields = [
        "barcode",
        "product_name",
        "brand",
        "price",
        "quantity"
    ]

    for field in required_fields:
        if field not in data:
            return jsonify({"error": f"{field} is required"}), 400

    new_id = max(item["id"] for item in inventory) + 1 if inventory else 1

    new_item = {
        "id": new_id,
        "barcode": data["barcode"],
        "product_name": data["product_name"],
        "brand": data["brand"],
        "price": data["price"],
        "quantity": data["quantity"]
    }

    inventory.append(new_item)

    return jsonify({
        "message": "Item added successfully",
        "item": new_item
    }), 201
@app.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_inventory_item(item_id):
    data = request.get_json()

    for item in inventory:
        if item["id"] == item_id:

            if "barcode" in data:
                item["barcode"] = data["barcode"]

            if "product_name" in data:
                item["product_name"] = data["product_name"]

            if "brand" in data:
                item["brand"] = data["brand"]

            if "price" in data:
                item["price"] = data["price"]

            if "quantity" in data:
                item["quantity"] = data["quantity"]

            return jsonify({
                "message": "Item updated successfully",
                "item": item
            }), 200

    return jsonify({"error": "Item not found"}), 404
@app.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_inventory_item(item_id):
    for item in inventory:
        if item["id"] == item_id:
            inventory.remove(item)

            return jsonify({
                "message": "Item deleted successfully"
            }), 200

    return jsonify({"error": "Item not found"}), 404
@app.route("/search/<barcode>", methods=["GET"])
def search_product(barcode):
    product = get_product_by_barcode(barcode)

    if product is None:
        return jsonify({
            "error": "Unable to retrieve product from OpenFoodFacts."
        }), 404

    return jsonify(product), 200
if __name__ == "__main__":
    app.run(debug=True)