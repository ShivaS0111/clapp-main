# Master product and service catalogs

Draft catalogs for every live Craftline business type. These files are for review. They are not imported into the local database.

A store currently sells from its own business catalog. These master lists are the shared starting set a business can copy, then price and offer at each store.

## What is included

- All 129 business types from the local `clapp` database
- Existing live catalog rows, reused as-is:
  - Kavya Retail Business: 77 Ladies Corner & Boutique products and 6 boutique services
  - Express Saloons: 54 Spa & Salon services
  - Store package `Hair Care Combo` (2 Tic-Tac Hair Clips and 1 Alterations)
- Existing category and brand names, plus new category names where a trade needs them
- Gathered products and services to bring each type to a fuller starter catalog

Live rows keep `source: "live"` and their current source IDs. Gathered rows use `source: "gathered"`. Selling prices stay optional. Live amounts are kept only as the current catalog reference.

## Files

- `existing/live-catalog.json` — export of live types, categories, brands, products, services and the current package
- `types/` — one JSON file per business type
- `index.json` — type list with product, service and package counts
- `schema.json` — file shape
- `validate.py` — checks counts, unique names, live-item reuse and visit locations

## Review notes

These are typical Indian store catalogs, not a complete SKU dump for every brand. HSN and SAC codes are suggested defaults. Stores still set their own selling price, stock and offering names.

Hotel, hospital, bank and similar types include sellable catalog names that Craftline can store today. Room nights, clinical records and VIN stock remain later vertical work.
