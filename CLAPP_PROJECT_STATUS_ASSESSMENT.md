# ClApp Project Status Assessment

Assessment date: 2026-12-30  
Scope: existing ClApp / Craftline workspace at `d:\work\clapp`  
Method: read-only source, schema, and configuration inspection, plus a live read of the local PostgreSQL `clapp` database and `/actuator/health`. No application source was changed. No dependencies were installed. No destructive database operations were run. Backend and dashboard tests were **not** re-executed in this assessment; earlier recorded results are cited only as prior evidence.

Assessed revisions:

| Checkout | Branch | HEAD | Notes |
| --- | --- | --- | --- |
| Root `d:\work\clapp` | `main` | `d9c989e` | Shared docs and adapters. Nested apps are independent Git checkouts. |
| Backend `ClappN/` | `dec26-dev` | `38de8b1` | Working tree clean at inspection. |
| Dashboard `clapp-dashboard/` | `2026-08-09-8tt0` | `7ff0040` | Working tree clean at inspection. Preview pricing files exist in this revision. |
| Design 1 `websites/1` | `main` | `fb065a2` | Public marketing site. |
| Design 2 `websites/2` | `main` | `e9ab167` | Public marketing site. |
| Website 3 `websites/3` | `main` | `9cc7906` | Public marketing site with admin-controlled theme. |

Shared context files such as `docs/ai-context/HANDOVER.md` and `FEATURE_ANNEXURE.md` still cite older backend/dashboard hashes (`9660cc3`, `54f0688`). This report assesses the current HEADs above.

Status labels used here:

- **COMPLETED**: implemented and functional, with source evidence of a working path. Live operational re-check is noted separately when the current local database has no tenant data.
- **PARTIALLY IMPLEMENTED**: some real functionality exists, with a remaining material gap.
- **IN PROGRESS**: incomplete implementation found in source. None of the vision domains were classified as in progress.
- **NOT IMPLEMENTED**: no meaningful implementation.
- **NEEDS VERIFICATION**: code exists, but this assessment could not confirm live behavior.

---

## 1. Executive Summary

### Overall maturity

ClApp today is a **working multi-tenant store operations platform**, not yet the full Business Operating System described in the product vision.

It already covers identity, businesses, stores, employees, RBAC, catalog, store offerings, lot stock, cash POS, sales invoices, GST snapshots, customer pickup and home delivery, bookings, salon-style scheduling, and a signed-in customer shop. Those slices have controllers, services, tables, and dashboard or customer routes.

It does **not** yet cover warehouses, procurement, double-entry accounting, e-invoice, e-way bill, marketplace commissions and settlements, a global product identity with many sellers, offline desktop POS, a partner/delivery app, or most finance and inventory intelligence.

Against the five-phase vision, the project is strongest in **Phase 1 store operations** and early **Phase 4 services and fulfilment**. Phase 2 accounting and Phase 3 marketplace settlement are largely absent. Phase 5 intelligence is limited to operational sales reports.

### What is currently working

Evidence of working source paths, previously exercised in local Chrome against earlier MySQL tenant data and still present in the current PostgreSQL schema:

- Login, refresh, logout, password recovery, invite first-login reset, and RBAC with business/store scope.
- Business, store, employee, membership, capability, GST settings, and audit pages.
- Product and service catalogs, categories, brands on forms, store offerings, packages, subscriptions, and promotions.
- Lot inventory with FEFO reservation, serial register and same-business serial transfer.
- Cash POS, with Cash as the default tender; saved-customer credit sales when the credit capability is on.
- Sales tax invoices and PDF, cash pickup, cash home delivery through staff delivery steps.
- Bookings, home visits, staff shifts/leave/eligibility, quotes, job cards, and customer visit feedback.
- Signed-in customer shop, wishlist, cart, cash pickup/delivery, and bookings.
- Public business signup and three marketing sites.
- Operational analytics on `/reports`.

Current runtime at assessment time: backend `http://127.0.0.1:9090/actuator/health` returned **UP** with database **PostgreSQL**. Flyway history is V1, V2, V3. Live `public` schema has 111 base tables, including `flyway_schema_history`. The local development database currently holds configuration seed data and no operational tenant rows, so this pass did **not** re-run a live POS sale.

### Major architectural observations

1. The backend is a **single Spring Boot 3.1.4 modular monolith**, not the Maven multi-module layout in the vision. Domain packages exist under `biz.craftline.server.feature.*`.
2. The live database is **PostgreSQL 16**, not MySQL. The earlier MySQL Flyway chain is archived in `ClappN/db/migration-mysql/`.
3. The dashboard is one React/Vite SPA that serves staff and the customer shop. Platform admin is `SYSTEM_ADMIN` in that same app.
4. There is **no desktop app, SQLite store, or sync engine**.
5. Catalog identity is **business/store offering**, not a platform-wide product with independent seller offers.
6. Stock is **store-scoped lot and counter inventory**, not a warehouse ledger with purchase documents.
7. Money movement is **order, payment, invoice, and customer-credit records**, not double-entry books.
8. Domain events, Redis, Kafka, and OAuth2/OIDC are absent. Auth is local JWT.

### Biggest risks

- Treating seeded permissions (`warehouse.*`, `vendor.*`, `vendor.commission.*`, `inventory.forecast`) or unused entities (`ReturnInfoEntity`) as finished features.
- Building marketplace, accounting, or warehouse features on the current store-offering and invoice model without a catalog/ledger redesign.
- Tenant isolation is implemented in filters and services, but this assessment did not re-audit every endpoint. Frontend-supplied workspace headers are checked against membership; that check must stay mandatory.
- Gateway capture, some refund permission paths, and several live signed-in workflows remain unverified or previously blocked.
- Documentation drift: older backend docs still describe MySQL; context annexure hashes lag current HEADs.
- Local JWT default secret and local DB credentials are acceptable only for development.

---

## 2. Existing Project Architecture

### Current Maven module structure

There is one Maven project:

- `ClappN/pom.xml` — `biz.craftline:server:0.0.1-SNAPSHOT`, parent Spring Boot `3.1.4`, Java 17, packaging JAR.
- No `<modules>` and no child POMs.

This is not `common-kernel` / `common-security` / multi-module Maven. Shared code lives in packages `config`, `enums`, `util`, and `thorough`.

### Backend architecture

Entry point: `ClappN/src/main/java/biz/craftline/server/ServerApplication.java`. Port 9090.

Feature packages:

`addressmanagement`, `analytics`, `audit`, `businessstore`, `businesstype`, `capability`, `couponmanagement`, `customerapp`, `customermanagement`, `employeemanagement`, `expresssaloons`, `gstcompliance`, `inventorymanagement`, `invoicemanagement`, `membership`, `ordermanagement`, `paymentmanagement`, `publicsite`, `sellerpush`, `sharedops`, `subscriptionmanagement`, `usermanagement`.

Layering is uneven. Several features use api/application/domain/infra. `capability`, `sellerpush`, `sharedops`, `analytics`, and `expresssaloons` are flatter.

Live REST/MVC controllers found: 53 source files named `*Controller.java`. `PaymentInfoController` is fully commented out. `PermissionDemoController` is a leftover demo.

Security:

- `SecurityConfig.java`: stateless JWT, BCrypt, method security.
- `JwtAuthenticationFilter.java`, `UserScopeFilter.java`, `MustChangePasswordFilter.java`, `AuthRateLimitFilter.java`.
- `@RequirePermission` enforced by interceptor and aspect.
- Workspace headers `X-Business-Id` and `X-Store-Id` select scope; membership is loaded from the database.
- OAuth2/OIDC: **NOT FOUND**.

Integrations present:

- Stripe Java SDK and Razorpay HTTP client, with webhook endpoints.
- Mail in log or SMTP mode.
- Seller web push.
- Local disk uploads under `/uploads`.
- GST calculation and invoice PDF.

Integrations absent:

- Redis, Kafka, object storage, e-invoice, e-way bill, SMS.

Observability:

- Actuator health/info/metrics/prometheus.
- Request IDs and JSON logs in prod.
- No tracing/APM.

### Frontend architecture

`clapp-dashboard` is React 18, Vite, TypeScript, React Router 6, Tailwind. Live router: `clapp-dashboard/src/MasterPage.tsx`. Staff shell: `DashboardShell.tsx`. Customer-only accounts mount `CustomerAppPage`.

Public unauthenticated catalog: `/express-saloons`.

Public marketing sites:

- `websites/1` port 5174
- `websites/2` port 5176
- `websites/3` port 5177
- leftover `website/` single-page signup site, not the live public trio

There is no separate ClApp Business Web, Partner App, or Platform Admin frontend. Those roles use the dashboard or public sites.

### Database architecture

Active Flyway:

- `ClappN/src/main/resources/db/migration/V1__baseline.sql` — PostgreSQL schema, 110 `CREATE TABLE` statements.
- `V2__seller_notification_triggers.sql` — seller inbox/push triggers.
- `V3__bootstrap_config.sql` — business types, categories, brands, country, currency, GST defaults, public site settings, roles, permissions, role grants.

Hibernate `ddl-auto=validate`. Dev JDBC is PostgreSQL on `127.0.0.1:5432/clapp`.

Archive only: `ClappN/db/migration-mysql/` V1–V77.

Tenant hierarchy in schema: `user` → `membership` (`business_id`) → `membership_store_scope` (`store_id`) → `store.business_id`. There is no warehouse level.

### Desktop architecture

**NOT IMPLEMENTED.** Workspace search found no Electron, Tauri, SQLite, outbox, or offline sync engine. Browser storage is limited to tokens, theme, POS drafts, and customer cart session storage.

### Module dependencies

Because there is one JAR, compile-time module boundaries are package conventions only. Feature packages call each other directly through Spring services. There is no enforced Maven dependency graph and no published domain-event bus. `ApplicationEventPublisher` / `@EventListener` / transactional outbox were **NOT FOUND** in backend Java sources.

---

## 3. Feature-by-Feature Status

### Business management — PARTIALLY IMPLEMENTED

| Capability | Status | Evidence | Gap |
| --- | --- | --- | --- |
| Multiple businesses | COMPLETED | `BusinessEntityController` `/api/business`; dashboard `/businesses`, `/business/:id`; `membership` | Current empty local DB was not used to re-prove two-tenant isolation in the browser. |
| Multiple stores | COMPLETED | `StoreController` `/api/stores`; `/stores`, `/store/:id`; store create requires location | Expenses and Suppliers tabs are hidden mock UI. |
| Warehouses | NOT IMPLEMENTED | No warehouse table. `WAREHOUSE_MANAGER` and `warehouse.*` exist only as seed names. | Store is the only stock location. |
| Employees and staff | COMPLETED | `EmployeeController`, `MembershipController`; `/employee-management`; store Personnel | — |
| RBAC and permissions | COMPLETED | `/api/roles`, `/api/permissions`, `/privileges`, `/user-role-permissions`; membership allow/deny | Preview page does not edit grants. |
| Business settings and capabilities | COMPLETED | `/api/capabilities`; `/capabilities`; GST `/gst-settings` | Type-level capability seed rows were empty in the MySQL backup and remain empty after PostgreSQL bootstrap. |
| Consolidated and store dashboards | PARTIALLY IMPLEMENTED | `/home` uses `RoleDashboardRouter`, which always returns `FallbackDashboard`. Store page has live tabs. | Dedicated role dashboards are not wired. |
| Business SaaS subscriptions | NOT IMPLEMENTED | `/subscriptions` sells store visit packages, not ClApp tenant plans | No platform billing of businesses. |
| Audit logs | COMPLETED | `audit_event`; `GET /api/audit-events`; `/audit-events` | Request bodies are not stored. |

### Inventory — PARTIALLY IMPLEMENTED

| Capability | Status | Evidence | Gap |
| --- | --- | --- | --- |
| Products and categories | COMPLETED | `business_product`, `categories`; `/manage-products`, `/categories` | Tenant catalog, not a global SKU. |
| Brands | PARTIALLY IMPLEMENTED | `/api/brands`; product/service forms | No dedicated `/brands` page. |
| Variants, attributes, units | NOT IMPLEMENTED | No variant/SKU/UOM columns. Quantities are integers. | Cannot sell loose kg/g/L goods as first-class units. |
| Stock and inventory ledger | PARTIALLY IMPLEMENTED | `product_lot`, `product_lot_transaction`, `store_inventory`, `store_inventory_transaction`; `/manage-lots` | Dual counters plus lot transactions. Not a single immutable inventory ledger. |
| Purchase orders and goods receipt | NOT IMPLEMENTED | Lot create records purchase cost and date only | Receiving a lot is not a PO/GRN lifecycle. |
| Suppliers | NOT IMPLEMENTED | Hidden mock `StoreSuppliers.tsx` | No supplier table. |
| Warehouses and locations | NOT IMPLEMENTED | Stock keyed by `store_id` | — |
| Inter-store / warehouse transfers | PARTIALLY IMPLEMENTED | Serial transfer in `SharedOpsService`; `/serials` | Lot quantity transfer is not implemented. `InventoryAction.TRANSFER` is unused. |
| Batch and serial tracking | PARTIALLY IMPLEMENTED | Lots have `lot_code`; `serialized_item` | Serials are not sold by POS scan. |
| Expiry | PARTIALLY IMPLEMENTED | `product_lot.expiry_at`; FEFO in `ProductLotRepository` | No expiry report or automatic expire job. |
| Barcode | NOT IMPLEMENTED | No barcode field | — |
| Stock valuation FIFO / weighted average | PARTIALLY IMPLEMENTED | Lot `unit_price` and `/manage-lots` stock worth | Allocation is FEFO, not FIFO or weighted average. No accounting valuation. |
| Minimum stock and reorder | PARTIALLY IMPLEMENTED | Low-stock query, default threshold 5 | No per-SKU reorder point or PO suggestion. |
| Reservation | COMPLETED | Lot block/unblock; `order_allocated_lot`; offerings with no lots sell without reservation | — |
| Purchase and sales returns | PARTIALLY IMPLEMENTED | Lot `RETURN` transaction API; cash refund APIs before fulfilment | No order-driven sales return or purchase return. |
| Ageing and dead stock | NOT IMPLEMENTED | Lot dates exist | No ageing buckets or dead-stock report. |

### Procurement — NOT IMPLEMENTED

No supplier, purchase order, goods receipt, or purchase invoice tables, APIs, or pages. Nearby artifacts are lot purchase cost and unused `vendor.*` permissions.

### Billing — PARTIALLY IMPLEMENTED

| Capability | Status | Evidence | Gap |
| --- | --- | --- | --- |
| Sales invoices | COMPLETED | `InvoiceController`; `/invoices`; PDF | Invoice email API has no invoice-screen action. |
| Quotations | PARTIALLY IMPLEMENTED | `sales_quote*`; `/quotes` | Cash quotes do not convert into POS orders or tax invoices. |
| Estimates | PARTIALLY IMPLEMENTED | Job-card estimate amount; `/job-cards` | Not a billing document. |
| Proforma invoices | NOT IMPLEMENTED | `GstRules` invoice kinds are tax invoice or bill of supply | — |
| Purchase invoices | NOT IMPLEMENTED | — | — |
| Sales and purchase returns | PARTIALLY IMPLEMENTED | Pickup/delivery cash refund APIs | `return_info` has an entity and no controller workflow. |
| Credit and debit notes | NOT IMPLEMENTED | Customer credit is a khata ledger, not a GST credit note | — |
| GST calculations | PARTIALLY IMPLEMENTED | Platform/business/store GST, HSN/SAC, order and invoice snapshots, TCS | No GSTR filing or GST returns. |
| E-invoice and e-way | NOT IMPLEMENTED | No IRN/QR/e-way fields | — |
| Payment methods | PARTIALLY IMPLEMENTED | Cash default; credit for saved customers; Razorpay and Stripe checkout exist | Live gateway capture was not verified in this assessment. Wallet/bank transfer are not active checkout options. Customer shop is cash. |
| Customer and supplier ledgers | PARTIALLY IMPLEMENTED | `customer_credit_entry`, `customers.credit_balance` | No supplier ledger. No printable customer statement. |

### Accounting — NOT IMPLEMENTED

No chart of accounts, journals, general ledger, AR/AP posting, bank reconciliation, P&L, balance sheet, cash flow, or trial balance. Sales invoices and payment rows are operational documents, not double-entry books. Cash received/change is recorded on `payment_info`; there is no till or bank book.

### POS — PARTIALLY IMPLEMENTED

Working path: `/pos` → `POSPage_refactored.tsx` → server price preview → Cash default in `AdvancedPOSPaymentModal.tsx` → cash receipt → complete → invoice. Coupons and manual discounts exist. Browser receipt print exists.

Gaps:

- Offline POS: **NOT IMPLEMENTED**. Drafts and in-session recovery only.
- Barcode scanner: **NOT IMPLEMENTED**.
- Dedicated receipt-printer integration: browser print only; hardware path **NEEDS VERIFICATION**.
- Current local DB has no store, so `/pos` only asks to select an active store.

### Marketplace — PARTIALLY IMPLEMENTED

| Capability | Status | Evidence | Gap |
| --- | --- | --- | --- |
| Customer registration | PARTIALLY IMPLEMENTED | `POST /api/auth/register`; staff customer create | No dedicated customer self-signup page on the dashboard. |
| Seller/business registration | PARTIALLY IMPLEMENTED | `POST /api/public/business-signup`; public create-account pages | Tenant onboarding, not marketplace seller application. |
| Seller verification / KYC | NOT IMPLEMENTED | `user.verified` is an account flag | — |
| Global product identity + seller offers | PARTIALLY IMPLEMENTED | `CustomerCatalog` groups shop offers; offerings remain store/business catalog rows | Not one platform product with Seller A/B/C options. |
| Search and discovery | COMPLETED | Signed-in `/customer/products` and `/customer/services`; `/api/customer-app/shop` | No public unauthenticated marketplace search except Express Saloons. |
| Seller comparison | PARTIALLY IMPLEMENTED | Grouped offers and sort in `CustomerShop.tsx` | No dedicated compare table. |
| Cart and checkout | PARTIALLY IMPLEMENTED | Per-store cash pickup/delivery cart | Checkout is per seller, cash only. |
| Coupons and promotions | COMPLETED | `/api/promotions`; `/promotions`; cart coupon | — |
| Wishlist and reviews | PARTIALLY IMPLEMENTED | Wishlist persisted; seller/item/visit ratings | Review model is split across several tables. |
| Seller dashboards | PARTIALLY IMPLEMENTED | Store/business dashboard and `/home` | Not a marketplace seller console. |
| Commissions and settlements | NOT IMPLEMENTED | `seller_settlement` is a GST/TCS remainder, not a payout | — |
| Recommendations | NOT IMPLEMENTED | Catalog sort only | — |

### Orders and fulfilment — PARTIALLY IMPLEMENTED

| Capability | Status | Evidence | Gap |
| --- | --- | --- | --- |
| Store pickup | COMPLETED | Customer pickup placement; staff collect cash and complete to `PICKUP_COMPLETED` | — |
| Home delivery | COMPLETED | `DeliveryWorkflow.java` staff steps through packed, dispatch, assign, out for delivery, delivered; `/deliveries` | Courier is free text. |
| Cancellation | COMPLETED | Unpaid cancel; paid cash uses refund APIs | Credit/paid cancel is blocked. |
| Partial fulfilment | NOT IMPLEMENTED | Enums exist; lifecycle is whole-order | — |
| Multi-seller orders and split | PARTIALLY IMPLEMENTED | Cart checkout loops sellers into separate orders | No parent marketplace order. |
| Returns, refunds, exchanges | PARTIALLY IMPLEMENTED | Pre-fulfilment cash refunds; payment refund API | No post-delivery return/restock. `EXCHANGED` is a status name only. |
| Delivery partners | NOT IMPLEMENTED | `delivery_info.courier_service` text | No partner roster. |
| Pickup/delivery OTP | NOT IMPLEMENTED | — | — |
| Tracking | PARTIALLY IMPLEMENTED | Optional tracking number | No carrier integration or customer tracking page. |

### Service management — PARTIALLY IMPLEMENTED

Working: service catalog, store offerings, packages, add-ons, professional pricing, bookings, staff assignment, scheduling, shifts, leave, eligibility, home/online visits, job cards, cash quotes, visit feedback.

Partial: service areas use coverage matching without a geocoder; home-visit addresses are not checked against coverage. Quotes do not convert to bookings. Execution has no checklists, photos, or customer sign-off.

Missing: service warranties, recurring appointment series, independent marketplace provider onboarding.

### Analytics — PARTIALLY IMPLEMENTED

`GET /api/analytics` and `/reports` cover sales, trends, payment method, store/branch comparison, product sell-through, customer totals, bookings, and geography. CSV/PDF export exists.

Missing or only nearby: purchase reports, margins, inventory ageing, expiry report, true dead-stock, stock valuation in analytics, fulfilment SLA, outstanding receivables report, GST returns, demand forecast, automated replenishment, AI assistant.

### Security — PARTIALLY IMPLEMENTED

Present: JWT login, session version revocation, RBAC, membership scope, audit events, payment webhook verification code, password hashing, must-change-password after invite.

Gaps versus vision: no OAuth2/OIDC, no object storage, local file uploads, in-memory rate limit, development JWT default, tokens in `localStorage`, no automated backup product, no alerting stack. Tenant checks exist but were not re-proven endpoint-by-endpoint in this pass.

### Offline synchronization — NOT IMPLEMENTED

No SQLite, local transaction outbox, idempotent sync queue, conflict resolution, or desktop POS. This is an architectural gap, not a missing screen.

### Application ecosystem

| Interface | Status | Evidence |
| --- | --- | --- |
| ClApp Desktop | NOT IMPLEMENTED | No desktop project |
| ClApp Business Web | PARTIALLY IMPLEMENTED | Dashboard staff app covers much of business operations |
| ClApp Customer App | PARTIALLY IMPLEMENTED | Signed-in shop inside the same dashboard SPA; no native mobile app |
| ClApp Partner App | NOT IMPLEMENTED | Delivery is staff `/deliveries` |
| ClApp Platform Admin | PARTIALLY IMPLEMENTED | `SYSTEM_ADMIN` pages in the dashboard; no separate admin product |

---

## 4. Database Assessment

### Existing tables and relationships

Active baseline creates 110 application tables. Live PostgreSQL confirmed 111 public base tables including Flyway history.

Core groups:

- Identity: `user`, `role`, `permission`, `role_permission`, `user_roles`, refresh and reset tokens
- Tenant: `business`, `store`, `membership`, membership permission/store/history tables, `employee_profile*`
- Catalog: `business_type`, `categories`, `brands`, `business_product*`, `business_service*`, offerings, packages, prices
- Inventory: `product_lot*`, `store_inventory*`, `serialized_item*`
- Commerce: `orders`, `order_items`, `order_allocated_lot`, `payment_info`, `payment_transaction`, `invoice*`, `customers`, `customer_credit_entry`, promotions, wishlist, ratings
- Services: `booking_*`, `slot_hold`, `employee_shift`, `employee_leave`, `employee_service*`, `job_card*`
- Ops: quotes, delivery rules, capabilities, GST config, audit, seller notifications, public site settings

### Tenant isolation

Business and store ownership is real in schema and security filters. Users are global. A user can belong to multiple businesses through `membership`. Inventory, orders, and invoices are store-scoped. Accounting is not business-scoped because accounting tables do not exist.

### Store and warehouse ownership

Stores belong to businesses. Warehouses do not exist. Serials can move between stores in one business. Lot stock cannot.

### Product/catalog design

There is no global `product` table. `business_product.business_id` may be null for a shared template, but selling happens through `store_offered_product` and `store_item_price`. Customer shop grouping is by catalog attributes, not a marketplace SKU master.

This needs **redesign** before the Samsung Galaxy S20 multi-seller example can be implemented correctly.

### Inventory ledger

Lot and store inventory transactions exist and checkout allocates FEFO. The design is still mixed: mutable quantity counters plus transaction rows. It is closer to a first ledger than to a warehouse/procurement ledger. Purchase, transfer, and valuation documents are missing.

### Accounting model

Absent. Do not extend invoice totals into a chart of accounts by increment. Double-entry needs its own business-scoped journal model.

### Missing tables and relationships

Not present: `warehouse`, `supplier`, `purchase_order`, `goods_receipt`, `purchase_invoice`, `chart_of_accounts`, `journal_entry`, `commission`, settlement batch, `delivery_partner`, e-invoice, e-way bill, barcode/variant/UOM, SaaS subscription/plan tables.

---

## 5. API Assessment

### Existing APIs

Representative live prefixes:

- Auth and me: `/api/auth`, `/api/me`, `/api/me/context`
- Admin: `/api/users`, `/api/roles`, `/api/permissions`, `/api/memberships`, `/api/employees`, `/api/audit-events`
- Org: `/api/business`, `/api/stores`, `/api/business-type`, `/api/capabilities`, `/api/gst`
- Catalog: `/api/business-product`, `/api/business-service`, `/api/categories`, `/api/brands`, `/api/store-product`, `/api/store-service`, `/api/store-offered-packages`
- Stock: `/api/product-lots`, `/api/store-inventory`
- Sales: `/api/orders`, `/api/invoices`, `/api/payments`, `/api/promotions`, `/api/customers`, `/api/customers/{id}/credit`
- Customer: `/api/customer-app`
- Services: `/api/booking-details`, `/api/shared`
- Public: `/api/public/business-signup`, `/api/public/business-types`, `/api/public/site-settings`
- Analytics: `/api/analytics`, `/api/offering-insights`

OpenAPI is enabled in development via springdoc.

### Missing APIs

Warehouses, suppliers, purchase orders, goods receipts, purchase invoices, accounting journals and statements, e-invoice, e-way, commissions, settlements, delivery-partner roster, OTP, barcode lookup, offline sync, SaaS billing, recommendations, KYC review.

### Incomplete APIs

- Quotes do not convert to orders.
- Returns entity has no workflow API.
- Invoice email has no dashboard action.
- Gateway payment APIs exist; live capture is **NEEDS VERIFICATION**.
- Refund permission `order.refund` has previously blocked an owner path.
- `/api/navigation-config` exists; live dashboard routing does not depend on the unused dynamic router.

### Authentication and authorization gaps

- Most endpoints require JWT and `@RequirePermission`.
- Workspace headers are selectors, then checked against membership.
- Some routes rely on service-level scope checks rather than method permissions, for example GST.
- `/capabilities` on the dashboard is not wrapped in `ProtectedRoute`.
- This assessment did not re-run the thorough IDOR suite. Prior CI defines that suite against PostgreSQL; local thorough run was not repeated here.

### API consistency

Order, booking, and payment statuses were remapped to independent lifecycle names. Dashboard and backend still keep duplicated status helpers (`LifecycleStatuses`, `PaymentStatuses`, `lifecycleStatus.ts`). Envelope and DTO drift has been a recurring frontend repair item. Current dashboard HEAD is `7ff0040`; this assessment did not re-run typecheck.

---

## 6. Desktop and Synchronization Assessment

| Topic | Status | Evidence |
| --- | --- | --- |
| SQLite implementation | NOT IMPLEMENTED | No SQLite dependency or schema |
| Offline operations | NOT IMPLEMENTED | POS drafts in `localStorage` only |
| Sync architecture | NOT IMPLEMENTED | No outbox, UUID client IDs for sales, or ack/revision protocol |
| Conflict handling | NOT IMPLEMENTED | — |
| Data isolation | NOT IMPLEMENTED | No local store/business database |
| Missing functionality | All desktop vision items | Windows POS, receipt printer device layer, background sync |

Web POS can continue only while the browser session and backend are available. That is not offline-first.

---

## 7. Architecture and Code Quality

### Circular dependencies

No Maven module cycle is possible because there is one module. Package-level coupling is high: order, inventory, catalog, customer app, and shared ops call each other directly.

### Duplicated functionality

- Live POS page plus unused `POSPage.tsx`
- Live business pages plus unused `BusinessPageNew.tsx` / `BusinessFormPage.tsx`
- Promotions replaced offers/coupons, but old pages remain
- Status rules duplicated across backend and dashboard
- Three public sites plus leftover `website/`
- Lot inventory and store inventory counters

### Shared-module design

There is no `common-*` Maven set. `sharedops` holds scheduling, quotes, serials, job cards, and notices. That is a pragmatic first slice, not the vision’s shared kernel.

### Domain boundary violations

- GST `seller_settlement` is easy to confuse with marketplace settlement.
- Store subscriptions are customer visit packs, not tenant SaaS.
- Seeded warehouse/vendor/commission permissions imply modules that do not exist.
- Customer shop and staff admin share one SPA and token store.

### Security issues

- Development JWT secret and local DB password live in tracked dev properties. Do not reuse them outside local work.
- Tokens in `localStorage`.
- CORS and Swagger are open in development profiles.
- Local PostgreSQL currently uses trust authentication.
- Rate limiting is in-process memory.
- Thorough authorization tests exist in CI definitions; they were not re-run in this assessment.

### Performance concerns

- Hibernate SQL logging is on in development.
- `spring.jpa.open-in-view` remains enabled by default.
- Catalog search and shop grouping are application-side.
- No Redis cache.
- Dashboard production build has previously warned on chunk size.

### Technical debt

Existing notes in `docs/ai-context/TECHNICAL_DEBT.md` remain relevant: duplicated lifecycle rules, overlapping inventory mutation paths, leftover mock store tabs, and documentation that still mentions MySQL. `DEBT-MIGRATION-01` is stale relative to the PostgreSQL V1–V3 chain.

---

## 8. Gap Analysis

### What already exists

A cash-first, tenant-scoped store system: onboarding, RBAC, catalog, lots, POS, invoices, GST snapshots, pickup, delivery, bookings, customer shop, operational reports, public signup, and PostgreSQL bootstrap.

### What is partially implemented

Inventory ledger, expiry, serials, quotes, GST, payments, customer shop marketplace behaviors, delivery tracking, service coverage, dashboards, analytics, and security hardening.

### What is missing

Warehouses, procurement, variants/units/barcode, double-entry accounting, e-invoice/e-way, marketplace KYC/commissions/settlements, global product identity, multi-seller parent orders, returns/exchanges, OTP, delivery partner app, desktop offline sync, SaaS billing, advanced BI, forecast, and replenishment.

### What needs architectural correction rather than incremental screens

1. **Catalog identity.** Separate platform product identity from seller offers before marketplace work.
2. **Inventory.** Move from store-lot counters toward a location-aware transaction ledger if warehouses and procurement are real requirements.
3. **Accounting.** Add a business-scoped double-entry model; do not grow invoices into a GL.
4. **Marketplace orders.** Introduce parent order / seller split rather than looping independent store checkouts.
5. **Desktop sync.** Requires a new local store, outbox, and conflict policy. The current web POS cannot be stretched into offline-first by drafts alone.
6. **Module boundaries.** If later extraction is a goal, start enforcing package APIs now. A Maven multi-module split is optional until the monolith’s domain seams are stable.
7. **Database.** Vision text still says MySQL. The running system is PostgreSQL. Future design should treat PostgreSQL as current, unless the owner explicitly reverses the cutover.

---

## 9. Recommended Development Roadmap

Do not start from a rewrite. Keep the working store operations path intact.

### Critical blockers before the full vision

1. Decide whether PostgreSQL remains the system of record.
2. Freeze catalog identity: tenant offering versus marketplace SKU.
3. Freeze accounting: operational invoices versus double-entry.
4. Freeze fulfilment: staff delivery versus partner network.
5. Re-verify tenant isolation and cash POS on a non-empty tenant after the PostgreSQL cutover. The current local DB has no store catalog.

### Quick wins that reuse existing paths

- Dedicated brand management page over `/api/brands`.
- Expiry and low-stock reports from existing lot data.
- Outstanding customer-credit report from `credit_balance`.
- Wire role dashboards already present as unused files, or delete them.
- Hide or remove unused offer/coupon/POS/business leftovers.
- Convert sales quotes into POS orders using current order APIs.
- Complete cash refund permission mapping for owners.

### Suggested sequence

**Now — stabilize Phase 1 on PostgreSQL**

- Restore or create a development tenant with store, catalog, and lots.
- Re-verify cash POS, invoice, pickup, and delivery.
- Close remaining cash refund and GST signed-in checks.
- Keep Cash as the default tender.

**Next — inventory and procurement foundation**

- Suppliers, purchase orders, goods receipt into lots.
- Lot transfer between stores.
- Units and barcode only after the catalog identity decision.
- Inventory ageing and valuation reports from existing lots.

**Then — financial management**

- Chart of accounts and journal posting from completed sales, receipts, and credit.
- Customer/supplier ledgers on top of journals.
- GST reports from existing invoice snapshots.
- Defer e-invoice/e-way until GST books exist.

**Then — marketplace**

- Seller verification.
- Global product plus seller offer.
- Cart that creates a parent order and seller splits.
- Commission and settlement only after payment capture is proven.

**Then — fulfilment, partner, desktop**

- OTP and partner assignment if delivery leaves staff-only operations.
- Desktop/offline only after online POS, stock reservation, and conflict rules are stable.

**Later — intelligence**

- Margins, forecast, and replenishment after purchase and valuation data exist.

### Architectural decisions that must be finalized

- PostgreSQL as current database versus any return to MySQL.
- Shared database with business isolation versus later dedicated databases.
- Modular monolith versus Maven multi-module split.
- JWT local auth versus OAuth2/OIDC.
- Marketplace required at launch versus internal operations first. Current product and cash-first MVP already allow businesses to operate without a public marketplace.
- Whether ClApp Desktop is still in the first release. It is not present in the repository.

---

## Evidence limitations

- This assessment inspected current source and the live empty-tenant PostgreSQL schema.
- It did not re-run `mvnw test`, dashboard `npm test`, or thorough PostgreSQL CI.
- It did not create businesses, stores, orders, or users.
- Prior live Chrome evidence in `docs/ai-context/TESTING.md` supports many COMPLETED operational slices, but that evidence was recorded on earlier MySQL tenant data. Those slices remain in source after the PostgreSQL cutover; they were not all re-clicked in this pass.
- Endpoint-by-endpoint authorization was not exhaustively re-audited.

## Baseline statement

Use this report as the current baseline:

1. **Exists:** tenant store operations, cash POS, invoices, GST snapshots, pickup/delivery, services/bookings, signed-in customer shop, RBAC, PostgreSQL schema and config seed.
2. **Partial:** inventory ledger, GST, payments, marketplace shopping, analytics, dashboards, security operations.
3. **Missing:** warehouses, procurement, accounting, e-invoice, marketplace settlement, desktop offline sync, partner app.
4. **Needs architectural correction:** catalog identity, inventory locations, accounting model, marketplace order split, offline sync.
5. **Implement next:** re-verify cash store operations on PostgreSQL with a development tenant, then procurement/inventory foundation, then accounting, then marketplace.

No new features were implemented as part of this assessment.
