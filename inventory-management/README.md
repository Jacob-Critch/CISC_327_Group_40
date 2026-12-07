# Inventory Management System (IMS)

A small Flask REST API for tracking products, suppliers, and stock transactions.
Data is stored **in memory** (plain Python objects, no database) and is reset
every time the app restarts — this project is meant to run before you've
covered databases.

## Setup

Ensure Nose.js is installed
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

The API runs at `http://127.0.0.1:5000`.

## Docker Setup
- Build an Image
```bash
docker build -t cisc327-a4 .
```
- Run the Image
```bash
docker run --rm -p 5000:5000 cisc327-a4
```
NOTE: the application opens a local server on port 5000
- Stop the Image
Press Ctrl+C or run
```bash
docker stop cisc327-a4
```
- NOTE: in-memory data does not persist after the container is terminated

## Web UI

Open `http://127.0.0.1:5000/` in a browser for a basic HTML front end (plain
forms and tables, no JavaScript) to add/delete products and suppliers, and
record stock transactions:

| Page | Path |
|---|---|
| Home | `/` |
| Products | `/ui/products` |
| Suppliers | `/ui/suppliers` |
| Transactions | `/ui/transactions` |
| Transactions | `/ui/business_relation_records` |

This UI is separate from the JSON API below — it's there so you can see the
app working without a REST client, and calls the same in-memory store.

## Entities

- **Product**: `id, name, sku, unit_price, quantity_on_hand`
- **Supplier**: `id, name, contact_email`
- **Transaction**: `id, product_id, supplier_id, type (IN/OUT), quantity, transaction_date`
- **Business_Relation_Record**: `id, supplier_id, quantity_deliveries, creation_date`

## JSON API Endpoints

| Method | Path | Description |
|---|---|---|
| POST | `/reset` | Clear current variables |
| GET | `/products` | List all products |
| POST | `/products` | Create a product |
| GET | `/products/<id>` | Get one product |
| PUT | `/products/<id>` | Update a product |
| DELETE | `/products/<id>` | Delete a product |
| GET | `/products/<id>/stock-level` | Current quantity on hand |
| PUT | `/products/<id>/is-below-reorder-level` | Detect and generate stock alerts on a product |
| GET | `/suppliers` | List all suppliers |
| POST | `/suppliers` | Create a supplier |
| GET | `/suppliers/<id>` | Get one supplier |
| PUT | `/suppliers/<id>` | Update a supplier |
| DELETE | `/suppliers/<id>` | Delete a supplier |
| POST | `/transactions` | Record a stock movement (`product_id`, `type`: IN/OUT, `quantity`, optional `supplier_id`) |
| GET | `/transactions?product_id=&supplier_id=` | Look up transactions |
| GET | `/business_relation_records` | List all business relation records |
| GET | `/business_relation_records/<id>` | Get one business relation record |
| POST | `/business_relation_records` | Create a business relation record |
| DELETE | `/business_relation_records/<id>` | Delete a business relation record |

## Tests
- Main Tests
```bash
pytest
```
- E2E Tests
Ensure the Docker or Flask app is running, then run:
```bash
python -m pytest tests/e2e -v --headed
```
