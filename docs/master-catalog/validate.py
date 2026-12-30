"""Validate master catalog review files."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LIVE = json.loads((ROOT / "existing" / "live-catalog.json").read_text(encoding="utf-8"))
TYPES_DIR = ROOT / "types"
VISIT = {"STORE", "HOME", "BOTH", "ONLINE"}


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def names(rows: list[dict]) -> list[str]:
    return [row["name"].strip().lower() for row in rows]


def main() -> int:
    errors: list[str] = []
    type_ids = {row["id"] for row in LIVE["businessTypes"]}
    files = sorted(TYPES_DIR.glob("*.json"))
    if len(files) != 129:
        errors.append(f"expected 129 type files, found {len(files)}")

    live_products = {row["name"] for row in LIVE["products"]}
    live_services = {row["name"] for row in LIVE["services"]}
    live_packages = {row["name"] for row in LIVE["packages"]}
    seen_ids: set[int] = set()
    index_rows = []

    for path in files:
        data = load(path)
        type_id = data.get("businessTypeId")
        seen_ids.add(type_id)
        products = data.get("products") or []
        services = data.get("services") or []
        packages = data.get("packages") or []
        total = len(products) + len(services)
        if total < 50:
            errors.append(f"{path.name}: only {total} products+services")
        if len(names(products)) != len(set(names(products))):
            errors.append(f"{path.name}: duplicate product names")
        if len(names(services)) != len(set(names(services))):
            errors.append(f"{path.name}: duplicate service names")
        for row in products:
            if not row.get("categories"):
                errors.append(f"{path.name}: product {row.get('name')} has no category")
        for row in services:
            if row.get("visitLocation") not in VISIT:
                errors.append(f"{path.name}: service {row.get('name')} has invalid visit location")
            if not row.get("categories"):
                errors.append(f"{path.name}: service {row.get('name')} has no category")
        if type_id == 129:
            missing_p = live_products - {row["name"] for row in products}
            missing_s = live_services - {row["name"] for row in services if row.get("source") == "live" or row["name"] in live_services}
            boutique_services = {row["name"] for row in LIVE["services"] if row["businessTypeId"] == 129}
            missing_s = boutique_services - {row["name"] for row in services}
            missing_pkg = live_packages - {row["name"] for row in packages}
            if missing_p:
                errors.append(f"{path.name}: missing live products {sorted(missing_p)[:8]}")
            if missing_s:
                errors.append(f"{path.name}: missing live services {sorted(missing_s)}")
            if missing_pkg:
                errors.append(f"{path.name}: missing live packages {sorted(missing_pkg)}")
        if type_id == 38:
            salon_services = {row["name"] for row in LIVE["services"] if row["businessTypeId"] == 38}
            missing_s = salon_services - {row["name"] for row in services}
            if missing_s:
                errors.append(f"{path.name}: missing live salon services {sorted(missing_s)[:8]}")
        index_rows.append(
            {
                "businessTypeId": type_id,
                "businessTypeName": data.get("businessTypeName"),
                "file": path.name,
                "products": len(products),
                "services": len(services),
                "packages": len(packages),
                "liveProducts": sum(1 for row in products if row.get("source") == "live"),
                "liveServices": sum(1 for row in services if row.get("source") == "live"),
            }
        )

    missing_types = type_ids - seen_ids
    extra_types = seen_ids - type_ids
    if missing_types:
        errors.append(f"missing type files for ids {sorted(missing_types)}")
    if extra_types:
        errors.append(f"unexpected type ids {sorted(extra_types)}")

    (ROOT / "index.json").write_text(
        json.dumps({"types": sorted(index_rows, key=lambda row: row["businessTypeId"] or 0)}, indent=2),
        encoding="utf-8",
    )

    if errors:
        print("FAILED")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"OK {len(files)} type files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
