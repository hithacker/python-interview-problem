
from flask import Flask, request, jsonify
from services.products_service import ProductsService
from utils.validators import parse_bool

app = Flask(__name__)
products_service = ProductsService()

@app.get("/api/products")
def list_products():
    try:
        in_stock_param = request.args.get("in_stock")
        in_stock = parse_bool(in_stock_param)
        items = products_service.get_products(in_stock=in_stock)
        return jsonify({"items": items, "count": len(items)}), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@app.patch("/api/products/<int:pid>")
def patch_product(pid: int):
    data = request.get_json(silent=True) or {}
    if "stock" not in data:
        return jsonify({"error": "Missing 'stock'"}), 400
    try:
        product = products_service.update_stock(pid, int(data["stock"]))
        return jsonify(product), 200
    except KeyError:
        return jsonify({"error": "Product not found"}), 404

if __name__ == "__main__":
    app.run(debug=True, port=8000)
