# Feature deep-completion plan (FE + BE contract)

**Goal:** Finish one feature at a time to ~100% — no “thin wired” leftovers. Each feature gets: backend contract audit → FE gap list → RBAC → UX polish → tests → manual smoke, then sign-off before the next feature.

**Apps status (this session):** Stopped. Vite (5173) and ClappN (9090) freed. Backend log note: login as `admin@clapp.com` worked; login page still advertises demo users `admin` / `admin123` (credential mismatch defect). JWT validation FAILED once (stale/invalid token). Flyway `outOfOrder` WARN (ops hygiene, not blocking).

**Method (repeat for every feature)**

```mermaid
flowchart TD
  audit[Audit_BE_API_and_perms] --> inventory[Inventory_FE_pages_services]
  inventory --> gaps[Gap_list_missing_wrong_mock]
  gaps --> rbac[RBAC_route_button_nav]
  rbac --> ui[UI_UX_consistency]
  ui --> tests[Unit_smoke_tests]
  tests --> signoff[Feature_signoff_100pct]
  signoff --> next[Next_feature]
```

**Definition of “100%” for a feature**
- All live BE endpoints for that domain used correctly (paths, payloads, errors)
- No mock/hardcoded data on the happy path
- Nav + `ProtectedRoute` + mutating `GatedButton`s match `RbacSeedData`
- Workspace headers (`X-Store-Id` / `X-Business-Id`) respected
- Empty/error/loading states clear; forms validate; server errors surfaced
- At least one focused unit test + short manual smoke checklist checked off

**Out of scope until BE exists:** reports, vendors, approvals polish; HR letter PDFs; cookie/BFF rewrite.

---

## Recommended order (one at a time)

| # | Feature | Why this order |
|---|---------|----------------|
| 1 | **Auth + workspace + RBAC shell** | Foundation; demo-cred bug; token/refresh; nav truth |
| 2 | **Business + Store** | Tenancy + `acceptLowerClientDiscount`; store tabs mock cleanup |
| 3 | **Catalog** (types, categories, products, services, store offerings, pricing) | Feeds POS |
| 4 | **POS + Orders** | Commerce core; server price; 409; promo apply |
| 5 | **Promotions** | Full admin vs `/api/promotions` (targets, usage, dates) |
| 6 | **Customers + Bookings + Packages** | Ops completeness |
| 7 | **Inventory + Lots** | Stock truth for POS |
| 8 | **Employees + membership history** | People ops to 100% |
| 9 | **Invoices + Payments** | Money path; refund/PDF/void |
| 10 | **Dashboard + prod bar** | Role homes, CI, env, dead-code freeze |

Start with **#1 Auth + workspace + RBAC** unless you specify another.

---

## Per-feature deep checklist (template)

For feature N:

1. **BE inventory** — Controllers, DTOs, permission codes, error statuses (400/401/403/409)
2. **FE inventory** — Live routes in `MasterPage.tsx` only; services/hooks/pages; mocks
3. **Gap matrix** — Missing endpoint, wrong path, unused field, mock vs API, UI dead ends
4. **Implement** — Close gaps; remove mocks from that feature’s happy path
5. **RBAC pass** — Role smoke: SYSTEM_ADMIN, BUSINESS_OWNER, STORE_MANAGER, CASHIER
6. **UI pass** — Consistent layout, forms, tables, confirm dialogs (no half-modals)
7. **Verify** — `npm test` for touched utils; manual smoke against running BE
8. **Sign-off note** — Short “done / deferred” in chat (not a big doc dump)

---

## Feature 1 — Auth + workspace + RBAC shell (first)

**Known defects / gaps**
- Login demo box shows `admin` / `admin123`; BE seed uses emails like `admin@clapp.com` (terminal)
- JWT FAILED once — audit refresh/expiry UX and clear bad tokens without infinite load
- Dual routing debt already moved to `deprecated/` — confirm nothing still imports it
- `NAV_CONFIG` vs `routePermissions` vs `ROUTE_ROLES` drift
- Credential logging removed; keep it that way
- Workspace switcher: validate store/business lists from `/api/me/context` only

**Done when:** Correct login UX for real seed users; refresh works; nav matches permissions; CASHIER cannot open admin routes; no stuck “Loading…” after bad token.

---

## Feature 2 — Business + Store

**Gaps to dig**
- Store detail tabs still use `mockStoreData` (promotions/expenses/etc.) — hide or replace with real APIs only where BE exists
- `acceptLowerClientDiscount` on forms — verify save/load round-trip to BE V22
- Business create/update fields vs BE DTO (hours, images, status)
- Metrics APIs wired and empty-state safe

---

## Feature 3 — Catalog + offerings + pricing

**Gaps to dig**
- Business vs store catalog ownership (`businessId`)
- Store assign/unassign multi-store
- Price: business default + store override; list APIs show resolved price
- POS catalog load must use same price source as place-order

---

## Feature 4 — POS + Orders

**Gaps to dig**
- Confirm zero `/api/pos` checkout calls remain
- Server totals after place-order shown to user (not only client cart)
- Catalog “no price” error UX
- 409 mismatch dialog full retry path
- Order list/detail field safety (`orderDate` vs `createdAt`, etc.)
- Cancel/complete/status + permissions

---

## Feature 5 — Promotions

**Gaps to dig**
- Targets UI (business/store/user/catalog)
- Min cart / max discount / redemption caps / schedule
- Usage stats page
- POS preview + apply aligned with BE preview DTO
- Remove/hide mock coupon/offer routes permanently

---

## Feature 6 — Customers + Bookings + Packages

**Gaps to dig**
- Scoped CRUD; store required on create
- Booking status workflow; package store requirement
- In-page RBAC parity with products

---

## Feature 7 — Inventory + Lots

**Gaps to dig**
- Low-stock; adjust; lot transactions; POS stock refresh after sale
- Permissions `inventory.*`

---

## Feature 8 — Employees + history

**Gaps to dig**
- Activate/deactivate reason UX (modal, not only `prompt`)
- History field mapping vs BE `MembershipHistoryResponse`
- Role/store assignment aligned with membership APIs
- Table status model (active/inactive) vs leaveDate

---

## Feature 9 — Invoices + Payments

**Gaps to dig**
- Generate/void/PDF/email vs BE
- Payment by-order + refund with real `providerPaymentId`
- Clean errors when Stripe/Razorpay keys missing
- Cashier denied refund/invoice create

---

## Feature 10 — Dashboard + prod bar

**Gaps to dig**
- Role-specific thin homes (not mock charts)
- CI green; real `VITE_API_BASE_URL`
- Dead mocks frozen; README accurate

---

## Working rules while executing

- **One feature branch of work at a time** — do not jump mid-feature to polish another
- Prefer fixing FE to match BE; only change BE if contract is wrong/incomplete
- No new mock services
- After each feature: short smoke (login → workspace → feature CRUD → permission deny)

## Immediate next step

On approval: start **Feature 1 (Auth + workspace + RBAC)** — investigate login/me-context/refresh/nav deeply, fix demo-cred + token UX, align permissions, then smoke all four roles.
