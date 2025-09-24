from typing import Optional, List
from repos.products_repo import get_all_products, update_product_stock

def filter_by_stock(products: List[dict], in_stock: Optional[bool]) -> List[dict]:
    if in_stock is None:
        return products
    if in_stock is True:
        return [p for p in products if p["stock"] > 0]
    else:
        return [p for p in products if p["stock"] == 0]

def list_products_service(in_stock: Optional[bool]) -> List[dict]:
    all_products = get_all_products()
    return filter_by_stock(all_products, in_stock)

def update_product_stock_service(pid: int, new_stock: int) -> dict:
    return update_product_stock(pid, new_stock)
