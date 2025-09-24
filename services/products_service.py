
from typing import Optional, List
from schemas import Product
from repos.products_repo import get_all_raw, update_stock_raw

def _to_domain(raw: dict) -> Product:
    # Map raw -> domain (correct mapping)
    return Product(
        id=raw["id"],
        category=raw["category"],
        name=raw["name"],
        price=raw["price"],
        stock=raw["stock"],
    )

def _filter_by_stock(items: List[Product], in_stock: Optional[bool]) -> List[Product]:
    if in_stock is None:
        return items
    if in_stock is True:
        # INTENTIONAL TYPO BUG ONLY HERE: 'stocked' instead of 'stock'
        return [p for p in items if getattr(p, "stocked", 0) > 0]
    else:
        return [p for p in items if getattr(p, "stocked", 0) == 0]

def list_products_service(in_stock: Optional[bool]) -> List[Product]:
    raws = get_all_raw()
    dom = [_to_domain(r) for r in raws]
    return _filter_by_stock(dom, in_stock)

def update_product_stock_service(pid: int, new_stock: int) -> Product:
    updated_raw = update_stock_raw(pid, new_stock)
    return _to_domain(updated_raw)
