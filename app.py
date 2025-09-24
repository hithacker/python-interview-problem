
from flask import Flask, request, jsonify
from utils.validators import parse_bool

app = Flask(__name__)

# Simple in-memory data store
PRODUCTS = [
    {"id": 1, "category": "Fruits",     "price": "$1", "stock": 1,  "name": "Apple"},
    {"id": 2, "category": "Fruits",     "price": "$1", "stock": 3,  "name": "Dragonfruit"},
    {"id": 3, "category": "Fruits",     "price": "$2", "stock": 0,  "name": "Passionfruit"},
    {"id": 4, "category": "Vegetables", "price": "$2", "stock": 20, "name": "Spinach"},
    {"id": 5, "category": "Vegetables", "price": "$4", "stock": 0,  "name": "Pumpkin"},
    {"id": 6, "category": "Vegetables", "price": "$1", "stock": 78, "name": "Peas"},
]

def filter_products(in_stock):
    if in_stock is None:
        return PRODUCTS
    if in_stock is True:
        return [p for p in PRODUCTS if p["stock"] > 0]
    else:
        return [p for p in PRODUCTS if p["stock"] == 0]

@app.get("/api/products")
def list_products():
    try:
        in_stock_param = request.args.get("in_stock")
        in_stock = parse_bool(in_stock_param)
        items = filter_products(in_stock)
        return jsonify({"items": items, "count": len(items)}), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.patch("/api/products/<int:pid>")
def patch_product(pid: int):
    data = request.get_json(silent=True) or {}
    if "stock" not in data:
        return jsonify({"error": "Missing 'stock'"}), 400
    
    for product in PRODUCTS:
        if product["id"] == pid:
            product["stock"] = int(data["stock"])
            return jsonify(product), 200
    
    return jsonify({"error": "Product not found"}), 404

if __name__ == "__main__":
    app.run(debug=True)
