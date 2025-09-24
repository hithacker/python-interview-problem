from typing import List, Dict

class ProductsRepository:
    def __init__(self):
        self._products = [
            {"id": 1, "category": "Fruits",     "price": "$1", "stock": 1,  "name": "Apple"},
            {"id": 2, "category": "Fruits",     "price": "$1", "stock": 3,  "name": "Dragonfruit"},
            {"id": 3, "category": "Fruits",     "price": "$2", "stock": 0,  "name": "Passionfruit"},
            {"id": 4, "category": "Vegetables", "price": "$2", "stock": 20, "name": "Spinach"},
            {"id": 5, "category": "Vegetables", "price": "$4", "stock": 0,  "name": "Pumpkin"},
            {"id": 6, "category": "Vegetables", "price": "$1", "stock": 78, "name": "Peas"},
        ]
    
    def find_all(self) -> List[Dict]:
        return self._products
    
    def update_stock(self, product_id: int, new_stock: int) -> Dict:
        for product in self._products:
            if product["id"] == product_id:
                product["stock"] = int(new_stock)
                return product
        raise KeyError("Product not found")
