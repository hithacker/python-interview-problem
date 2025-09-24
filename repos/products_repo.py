from typing import List, Dict

# Simple in-memory data store
_PRODUCTS: List[Dict] = [
    {"id": 1, "category": "Fruits",     "price": "$1", "stock": 1,  "name": "Apple"},
    {"id": 2, "category": "Fruits",     "price": "$1", "stock": 3,  "name": "Dragonfruit"},
    {"id": 3, "category": "Fruits",     "price": "$2", "stock": 0,  "name": "Passionfruit"},
    {"id": 4, "category": "Vegetables", "price": "$2", "stock": 20, "name": "Spinach"},
    {"id": 5, "category": "Vegetables", "price": "$4", "stock": 0,  "name": "Pumpkin"},
    {"id": 6, "category": "Vegetables", "price": "$1", "stock": 78, "name": "Peas"},
]

def get_all_products() -> List[Dict]:
    return _PRODUCTS

def update_product_stock(pid: int, stock: int) -> Dict:
    for product in _PRODUCTS:
        if product["id"] == pid:
            product["stock"] = int(stock)
            return product
    raise KeyError("Product not found")
