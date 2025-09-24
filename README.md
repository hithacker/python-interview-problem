
# Flask Debugging Challenge — Fruits & Vegetables

## Endpoints
- `GET /api/products?in_stock=true|false`
- `PATCH /api/products/<id>` with JSON `{ "stock": <int> }`

## Expected Behavior
- Each item: `id, category, name, price, stock`.
- `in_stock=true` → only items with `stock > 0`.
- `in_stock=false` → only items with `stock == 0`.
- After PATCH, subsequent GET reflects the new stock.

## Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
export FLASK_APP=app:create_app
flask run
# or
python app.py
```

## Candidate Task
The API mostly works, but filtering by `in_stock` returns the wrong results and sometimes shows wrong data.
Find and fix the issue so behavior matches the spec.
(Hint: It's a small naming mismatch in one place.)

## Quick Manual Checks
- GET /api/products
- GET /api/products?in_stock=true
- GET /api/products?in_stock=false
- PATCH /api/products/5 { "stock": 10 } → then GET confirm it's now in-stock.
