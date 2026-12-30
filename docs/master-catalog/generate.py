"""Merge live catalog rows with gathered type seeds into review files."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LIVE = json.loads((ROOT / "existing" / "live-catalog.json").read_text(encoding="utf-8"))
SEEDS = ROOT / "seeds"
TYPES = ROOT / "types"


def slug(name: str) -> str:
    value = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return value or "type"


def live_product(row: dict) -> dict:
    brands = list(row.get("brands") or [])
    if row.get("brand") and row["brand"] not in brands:
        brands.insert(0, row["brand"])
    return {
        "name": row["name"],
        "description": row.get("description") or row["name"],
        "searchNames": row.get("searchNames") or [],
        "categories": row.get("categories") or ["Daily Use Essentials"],
        "brands": brands,
        "hsnCode": row.get("hsnCode"),
        "amount": row.get("amount"),
        "mrp": row.get("mrp"),
        "source": "live",
        "sourceId": row.get("sourceId"),
        "sourceBusinessId": row.get("sourceBusinessId"),
    }


def live_service(row: dict) -> dict:
    duration = row.get("durationMinutes")
    return {
        "name": row["name"],
        "description": row.get("description") or row["name"],
        "searchNames": row.get("searchNames") or [],
        "categories": row.get("categories") or ["Boutique Services"],
        "brands": row.get("brands") or [],
        "durationMinutes": duration,
        "visitLocation": row.get("visitLocation") or "STORE",
        "sacCode": row.get("sacCode"),
        "amount": row.get("amount"),
        "mrp": row.get("mrp"),
        "minCost": row.get("minCost"),
        "source": "live",
        "sourceId": row.get("sourceId"),
        "sourceBusinessId": row.get("sourceBusinessId"),
    }


def gathered_product(row: dict) -> dict:
    return {
        "name": row["name"],
        "description": row.get("description") or row["name"],
        "searchNames": row.get("searchNames") or [],
        "categories": row.get("categories") or ["Daily Use Essentials"],
        "brands": row.get("brands") or [],
        "hsnCode": row.get("hsnCode"),
        "amount": None,
        "mrp": row.get("mrp"),
        "source": "gathered",
        "sourceId": None,
        "sourceBusinessId": None,
    }


def gathered_service(row: dict) -> dict:
    visit = row.get("visitLocation") or "STORE"
    return {
        "name": row["name"],
        "description": row.get("description") or row["name"],
        "searchNames": row.get("searchNames") or [],
        "categories": row.get("categories") or ["General Services"],
        "brands": row.get("brands") or [],
        "durationMinutes": row.get("durationMinutes"),
        "visitLocation": visit,
        "sacCode": row.get("sacCode"),
        "amount": None,
        "mrp": None,
        "minCost": None,
        "source": "gathered",
        "sourceId": None,
        "sourceBusinessId": None,
    }


def unique(rows: list[dict]) -> list[dict]:
    seen: set[str] = set()
    out = []
    for row in rows:
        key = row["name"].strip().lower()
        if key in seen:
            continue
        seen.add(key)
        out.append(row)
    return out


def related_live(type_id: int, type_name: str) -> tuple[list[dict], list[dict], list[dict]]:
    products: list[dict] = []
    services: list[dict] = []
    packages: list[dict] = []

    boutique_types = {
        86,  # Clothing Store
        88,  # Jewelry Store
        89,  # Tailor Shop
        90,  # Fashion Design Studio
        92,  # Accessories Boutique
        129,  # Ladies Corner & Boutique
    }
    beauty_product_types = {1, 3, 5, 34, 35, 38, 86, 92, 111, 129}
    salon_types = {38, 40}

    if type_id in boutique_types or type_id in beauty_product_types:
        for row in LIVE["products"]:
            cats = set(row.get("categories") or [])
            beauty = cats & {
                "Skincare and Personal Care",
                "Makeup Products",
                "Daily Use Essentials",
                "Hair Accessories",
            }
            jewellery = cats & {"Jewellery", "Bangles", "Traditional Hair Jewellery"}
            bags = cats & {"Bags and Fashion Accessories"}
            if type_id == 129:
                products.append(live_product(row))
            elif type_id in {86, 92} and (beauty or jewellery or bags or "Hair Accessories" in cats):
                products.append(live_product(row))
            elif type_id == 88 and jewellery:
                products.append(live_product(row))
            elif type_id in beauty_product_types and beauty:
                products.append(live_product(row))

    if type_id in {89, 90, 129}:
        for row in LIVE["services"]:
            if row["businessTypeId"] == 129:
                services.append(live_service(row))

    if type_id in salon_types:
        for row in LIVE["services"]:
            if row["businessTypeId"] == 38:
                services.append(live_service(row))

    if type_id == 129:
        packages.append(
            {
                "name": "Hair Care Combo",
                "description": "Live store package with Tic-Tac Hair Clips and Alterations.",
                "items": [
                    {"kind": "PRODUCT", "name": "Tic-Tac Hair Clips", "quantity": 2},
                    {"kind": "SERVICE", "name": "Alterations", "quantity": 1},
                ],
                "amount": 220.0,
                "mrp": 350.0,
                "source": "live",
                "sourceId": 1,
            }
        )
    return products, services, packages


def load_seed(type_id: int) -> dict:
    path = SEEDS / f"{type_id:03d}.json"
    if not path.exists():
        return {"products": [], "services": [], "packages": []}
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    TYPES.mkdir(parents=True, exist_ok=True)
    for business_type in LIVE["businessTypes"]:
        type_id = business_type["id"]
        live_products, live_services, live_packages = related_live(
            type_id, business_type["businessName"]
        )
        seed = load_seed(type_id)
        products = unique(live_products + [gathered_product(row) for row in seed.get("products") or []])
        services = unique(live_services + [gathered_service(row) for row in seed.get("services") or []])
        packages = live_packages + [
            {
                "name": row["name"],
                "description": row.get("description") or row["name"],
                "items": row.get("items") or [],
                "amount": None,
                "mrp": None,
                "source": "gathered",
                "sourceId": None,
            }
            for row in seed.get("packages") or []
            if row["name"] != "Hair Care Combo"
        ]
        payload = {
            "businessTypeId": type_id,
            "businessTypeName": business_type["businessName"],
            "businessTypeStatus": business_type["status"],
            "description": business_type.get("description") or "",
            "reviewStatus": "draft",
            "notes": "Draft master catalog for review. Live rows are reused from the local database.",
            "products": products,
            "services": services,
            "packages": packages,
        }
        filename = f"{type_id:03d}-{slug(business_type['businessName'])}.json"
        (TYPES / filename).write_text(
            json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(f"{filename}: {len(products)} products, {len(services)} services, {len(packages)} packages")


if __name__ == "__main__":
    main()
