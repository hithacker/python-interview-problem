from typing import Optional, List
from repos.products_repo import ProductsRepository

class ProductsService:
    def __init__(self):
        self.repository = ProductsRepository()
    
    def get_products(self, in_stock: Optional[bool] = None) -> List[dict]:
        all_products = self.repository.find_all()
        return self._filter_by_stock(all_products, in_stock)
    
    def update_stock(self, product_id: int, new_stock: int) -> dict:
        return self.repository.update_stock(product_id, new_stock)
    
    def _filter_by_stock(self, products: List[dict], in_stock: Optional[bool]) -> List[dict]:
        if in_stock is None:
            return products
        if in_stock is True:
            return [p for p in products if p.get("stocked", 0) > 0]
        else:
            return [p for p in products if p.get("stocked", 0) == 0]
