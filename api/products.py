
from flask import Blueprint, request, jsonify
from services.products_service import list_products_service, update_product_stock_service
from utils.validators import parse_bool

bp = Blueprint("products", __name__)

@bp.get("/products")
def list_products():
    try:
        in_stock_param = request.args.get("in_stock")
        in_stock = parse_bool(in_stock_param)  # None/True/False
        items = list_products_service(in_stock=in_stock)
        return jsonify({"items": [p.model_dump() for p in items], "count": len(items)}), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400

@bp.patch("/products/<int:pid>")
def patch_product(pid: int):
    data = request.get_json(silent=True) or {}
    if "stock" not in data:
        return jsonify({"error": "Missing 'stock'"}), 400
    try:
        product = update_product_stock_service(pid, int(data["stock"]))
        return jsonify(product.model_dump()), 200
    except KeyError:
        return jsonify({"error": "Product not found"}), 404
