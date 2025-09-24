
from typing import List, Dict

# Fake DB with fruits & vegetables dataset (correct key: 'stock')
_PRODUCTS: List[Dict] = [
    {"id": 1, "category": "Fruits",     "price": "$1", "stock": 1,  "name": "Apple"},
    {"id": 2, "category": "Fruits",     "price": "$1", "stock": 3,  "name": "Dragonfruit"},
    {"id": 3, "category": "Fruits",     "price": "$2", "stock": 0,  "name": "Passionfruit"},
    {"id": 4, "category": "Vegetables", "price": "$2", "stock": 20, "name": "Spinach"},
    {"id": 5, "category": "Vegetables", "price": "$4", "stock": 0,  "name": "Pumpkin"},
    {"id": 6, "category": "Vegetables", "price": "$1", "stock": 78, "name": "Peas"},
]

def get_all_raw() -> List[Dict]:
    return _PRODUCTS

def update_stock_raw(pid: int, stock: int) -> Dict:
    for p in _PRODUCTS:
        if p["id"] == pid:
            p["stock"] = int(stock)
            return p
    raise KeyError("not found")
