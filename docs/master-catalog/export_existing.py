"""Export live Craftline catalog rows for master-catalog reuse."""
from __future__ import annotations

import json
import subprocess
from pathlib import Path

MYSQL = r"C:\Program Files\MySQL\MySQL Server 8.0\bin\mysql.exe"
OUT = Path(__file__).resolve().parent / "existing"


def query(sql: str) -> list[dict]:
    result = subprocess.run(
        [
            MYSQL,
            "-h",
            "127.0.0.1",
            "-P",
            "3306",
            "-u",
            "root",
            "-D",
            "clapp",
            "--batch",
            "--raw",
            "--default-character-set=utf8mb4",
            "-e",
            sql,
        ],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    lines = [line for line in result.stdout.splitlines() if line and not line.startswith("mysql:")]
    if not lines:
        return []
    headers = lines[0].split("\t")
    rows = []
    for line in lines[1:]:
        values = line.split("\t")
        row = {}
        for i, header in enumerate(headers):
            value = values[i] if i < len(values) else ""
            row[header] = None if value == "NULL" else value
        rows.append(row)
    return rows


def split_list(value: str | None) -> list[str]:
    if not value:
        return []
    return [part for part in value.split(" | ") if part]


def parse_json_list(value: str | None) -> list[str]:
    if not value:
        return []
    try:
        parsed = json.loads(value)
    except json.JSONDecodeError:
        return []
    if isinstance(parsed, list):
        return [str(item) for item in parsed if item]
    return []


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)

    types = query(
        "SELECT id, business_name, description, status FROM business_type ORDER BY id"
    )
    categories = query("SELECT id, name, parent_id FROM categories ORDER BY id")
    brands = query("SELECT id, name FROM brands ORDER BY id")

    products = query(
        """
        SELECT p.id, p.name, p.description, p.status, p.business_id, p.business_type,
               bt.business_name, p.amount, p.mrp, p.hsn_code, p.tax_classification,
               p.search_names, br.name AS brand,
               GROUP_CONCAT(DISTINCT c.name ORDER BY c.id SEPARATOR ' | ') AS categories,
               GROUP_CONCAT(DISTINCT extra_bt.business_name ORDER BY extra_bt.id SEPARATOR ' | ') AS business_types,
               GROUP_CONCAT(DISTINCT extra_br.name ORDER BY extra_br.id SEPARATOR ' | ') AS brands
        FROM business_product p
        LEFT JOIN business_type bt ON bt.id = p.business_type
        LEFT JOIN brands br ON br.id = p.brand
        LEFT JOIN business_product_categories pc ON pc.product_id = p.id
        LEFT JOIN categories c ON c.id = pc.category_id
        LEFT JOIN business_product_business_types pbt ON pbt.product_id = p.id
        LEFT JOIN business_type extra_bt ON extra_bt.id = pbt.business_type_id
        LEFT JOIN business_product_brands pb ON pb.product_id = p.id
        LEFT JOIN brands extra_br ON extra_br.id = pb.brand_id
        GROUP BY p.id, p.name, p.description, p.status, p.business_id, p.business_type,
                 bt.business_name, p.amount, p.mrp, p.hsn_code, p.tax_classification,
                 p.search_names, br.name
        ORDER BY p.id
        """
    )
    services = query(
        """
        SELECT s.id, s.service_name, s.description, s.status, s.business_id, s.business_type,
               bt.business_name, s.amount, s.mrp, s.min_cost, s.duration, s.visit_location,
               s.sac_code, s.tax_classification, s.search_names,
               GROUP_CONCAT(DISTINCT c.name ORDER BY c.id SEPARATOR ' | ') AS categories,
               GROUP_CONCAT(DISTINCT extra_bt.business_name ORDER BY extra_bt.id SEPARATOR ' | ') AS business_types,
               GROUP_CONCAT(DISTINCT extra_br.name ORDER BY extra_br.id SEPARATOR ' | ') AS brands
        FROM business_service s
        LEFT JOIN business_type bt ON bt.id = s.business_type
        LEFT JOIN business_service_categories sc ON sc.service_id = s.id
        LEFT JOIN categories c ON c.id = sc.category_id
        LEFT JOIN business_service_business_types sbt ON sbt.service_id = s.id
        LEFT JOIN business_type extra_bt ON extra_bt.id = sbt.business_type_id
        LEFT JOIN business_service_brands sb ON sb.service_id = s.id
        LEFT JOIN brands extra_br ON extra_br.id = sb.brand_id
        GROUP BY s.id, s.service_name, s.description, s.status, s.business_id, s.business_type,
                 bt.business_name, s.amount, s.mrp, s.min_cost, s.duration, s.visit_location,
                 s.sac_code, s.tax_classification, s.search_names
        ORDER BY s.id
        """
    )
    packages = query(
        """
        SELECT id, store_id, name, description, status, price, total_mrp, total_selling_price, search_names
        FROM store_offered_package
        ORDER BY id
        """
    )

    existing_products = []
    for row in products:
        existing_products.append(
            {
                "sourceId": int(row["id"]),
                "sourceBusinessId": int(row["business_id"]) if row["business_id"] else None,
                "name": row["name"],
                "description": row["description"],
                "searchNames": parse_json_list(row["search_names"]),
                "status": int(row["status"]) if row["status"] is not None else 1,
                "businessTypeId": int(row["business_type"]) if row["business_type"] else None,
                "businessTypeName": row["business_name"],
                "businessTypes": split_list(row["business_types"]),
                "categories": split_list(row["categories"]),
                "brand": row["brand"],
                "brands": split_list(row["brands"]),
                "amount": float(row["amount"]) if row["amount"] not in (None, "") else None,
                "mrp": float(row["mrp"]) if row["mrp"] not in (None, "") else None,
                "hsnCode": row["hsn_code"],
                "taxClassification": row["tax_classification"],
            }
        )

    existing_services = []
    for row in services:
        existing_services.append(
            {
                "sourceId": int(row["id"]),
                "sourceBusinessId": int(row["business_id"]) if row["business_id"] else None,
                "name": row["service_name"],
                "description": row["description"],
                "searchNames": parse_json_list(row["search_names"]),
                "status": int(row["status"]) if row["status"] is not None else 1,
                "businessTypeId": int(row["business_type"]) if row["business_type"] else None,
                "businessTypeName": row["business_name"],
                "businessTypes": split_list(row["business_types"]),
                "categories": split_list(row["categories"]),
                "brands": split_list(row["brands"]),
                "amount": float(row["amount"]) if row["amount"] not in (None, "") else None,
                "mrp": float(row["mrp"]) if row["mrp"] not in (None, "") else None,
                "minCost": float(row["min_cost"]) if row["min_cost"] not in (None, "") else None,
                "durationMinutes": int(row["duration"]) if row["duration"] not in (None, "") else None,
                "visitLocation": row["visit_location"] or "STORE",
                "sacCode": row["sac_code"],
                "taxClassification": row["tax_classification"],
            }
        )

    payload = {
        "exportedFrom": "local clapp database",
        "businessTypes": [
            {
                "id": int(row["id"]),
                "businessName": row["business_name"],
                "description": row["description"],
                "status": int(row["status"]) if row["status"] is not None else 0,
            }
            for row in types
        ],
        "categories": [
            {
                "id": int(row["id"]),
                "name": row["name"],
                "parentId": int(row["parent_id"]) if row["parent_id"] else None,
            }
            for row in categories
        ],
        "brands": [{"id": int(row["id"]), "name": row["name"]} for row in brands],
        "products": existing_products,
        "services": existing_services,
        "packages": [
            {
                "sourceId": int(row["id"]),
                "storeId": int(row["store_id"]) if row["store_id"] else None,
                "name": row["name"],
                "description": row["description"],
                "status": int(row["status"]) if row["status"] is not None else 1,
                "sellingPrice": float(row["total_selling_price"] or row["price"]) if (row["total_selling_price"] or row["price"]) not in (None, "") else None,
                "mrp": float(row["total_mrp"]) if row["total_mrp"] not in (None, "") else None,
                "searchNames": parse_json_list(row["search_names"]),
            }
            for row in packages
        ],
    }

    (OUT / "live-catalog.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(
        f"types={len(payload['businessTypes'])} "
        f"categories={len(payload['categories'])} "
        f"brands={len(payload['brands'])} "
        f"products={len(payload['products'])} "
        f"services={len(payload['services'])} "
        f"packages={len(payload['packages'])}"
    )


if __name__ == "__main__":
    main()
