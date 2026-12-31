# Project status

## Current checkpoint · 2026-12-30

- Revisions: root `main` `d9c989e`, backend `38de8b1` on `dec26-dev`, dashboard `7ff0040` on `2026-08-09-8tt0`, design 1 `fb065a2` on `main`, design 2 `e9ab167` on `main`, website 3 `9cc7906` on `main`. Application source is committed locally and not pushed. Backend logs, uploaded prescription check files and dashboard pricing preview files are left out of commits.
- Schema: PostgreSQL Flyway V1 through V3. The local `clapp` database is at V3. Kavya Ladies Corner has store Kavya with the live boutique catalog, lots, Hair Care Combo, cash POS sales and an Alterations booking. Express Saloons has Hitech City and Banjara Hills with the 54 salon services. Haircut is bookable on both branches. Remaining Express services still need selling prices. [Testing](TESTING.md#latest-kavya-and-express-saloons-store-catalog-checks)
- PostgreSQL cutover: local development uses PostgreSQL 16. Business types, categories, brands, roles, permissions and role-permission grants loaded. Dashboard catalog, privilege and empty tenant screens opened. After a later restart the same seed counts and empty tenant screens remained. Workspace `start-postgres.ps1` starts the portable server when it is down and leaves a running `clapp` database alone. [Testing](TESTING.md#latest-portable-postgresql-start-script-checks)
- Customer credit: POS keeps Cash as the default tender. A saved customer can be sold on credit when `CREDIT` is enabled. Recording credit marks the order paid and keeps the unpaid amount on the customer ledger. Customer detail shows outstanding, recent entries and repayments. A printable credit statement is still absent. [Testing](TESTING.md#latest-pos-customer-credit-checks)
- Public sites: design 1 in `websites/1` on port 5174, design 2 in `websites/2` on port 5176 and website 3 in `websites/3` on port 5177 show how a business benefits from selling, booking and running stores, show Launch as open now, share page links, and create a business account. Clapp admin publishes website 3 theme and regular or detailed content. Official Facebook, Instagram and YouTube URLs stay unset until they are added. [Testing](TESTING.md#latest-website-3-checks)
- Account emails: account created, invite, password reset, account activate or deactivate, and staff-access emails are sent. An invite login must set a new password before other access. [Testing](TESTING.md#latest-account-email-checks)
- Header width: customer shop and signed-in dashboard bodies stay within the header width. [Testing](TESTING.md#latest-header-width-checks)
- Dark theme tiles: dashboard, permission, Express Saloons and customer catalog tiles use `#1b24219e`. Search fields and dialogs stay solid. [Testing](TESTING.md#latest-dark-theme-tile-checks)
- Permission pages: `/user-role-permissions` and `/privileges` show readable role names, permission titles and allowed counts. User Role Permissions stays preview-only. [Testing](TESTING.md#latest-permission-page-checks)
- Translucent dark gray backgrounds: dark theme gray and remapped white backgrounds use `#31403b52`. Search fields stay solid. [Testing](TESTING.md#latest-translucent-dark-gray-background-checks)
- Store page order lists: Recent Activity, Orders and Sales on `/store/:id` show the latest order first. [Testing](TESTING.md#latest-store-page-order-list-checks)
- Translucent dark tiles: dark dashboard tiles and cards use a translucent fill. Search fields and dialogs stay solid. [Testing](TESTING.md#latest-translucent-tile-checks)
- Header and Craftline bar: the dashboard header and the Craftline sidebar bar share one height and the sidebar color, with a vertical line between the sidebar and the page. [Testing](TESTING.md#latest-header-and-craftline-bar-checks)
- Dark theme dividers: horizontal lines and list dividers are semi-transparent. [Testing](TESTING.md#latest-dark-theme-divider-checks)
- Business list: contact, operating hours and address stay on the list, and description opens from an info icon. [Testing](TESTING.md#latest-business-list-description-checks)
- Catalog search: every typed word is matched, and products, services, packages and subscriptions can store optional search names. [Testing](TESTING.md#latest-catalog-search-checks)
- Prescription upload: a store can enable the switch. POS and customer checkout can attach an optional prescription ID and file to the order, and order detail shows them for dispensing. [Testing](TESTING.md#latest-prescription-upload-checks)
- Store create: location, area, city, state and country are required. Latitude and longitude are optional. Products, services and packages are recorded with the related capabilities, and optional capabilities can be configured later. [Testing](TESTING.md#latest-store-location-and-offering-checks)
- Dark theme: names, prices, statuses and actions stay readable on login, the customer shop, Express Saloons and the signed-in dashboard. [Testing](TESTING.md#latest-dark-theme-checks)
- Customer catalog list layout: on screens 1120px and wider, Products and Services list view shows two cards per row. [Testing](TESTING.md#latest-customer-catalog-list-layout-checks)
- Customer catalog scroll: filters stay aligned under the header while the catalog scrolls. [Testing](TESTING.md#latest-customer-catalog-scroll-checks)
- Customer discount and product labels: catalog offers include MRP. Tiles show the store name, brand, discount, seller rating, price and MRP. Category and master-product labels stay off the customer product display. [Testing](TESTING.md#latest-customer-discount-and-product-label-checks)
- Category and brand highlights: small clickable colored text with no pill border. Clicking a label filters the customer catalog. [Testing](TESTING.md#latest-category-and-brand-highlight-checks)
- Customer catalog layout: tiles have a box shadow, and the catalog switches between grid and list. Large screens start in grid, and smaller screens start in list. [Testing](TESTING.md#latest-customer-catalog-layout-checks)
- Customer catalog tiles: product and service tiles are smaller, and **Add to cart** and **Order for pickup** stay readable. Cart add, quantity, remove and reload were checked. [Testing](TESTING.md#latest-customer-tile-and-cart-checks)
- Selected status tabs: `/deliveries` and `/orders` keep the selected tab label readable. [Testing](TESTING.md#latest-selected-status-tab-checks)
- Customer routes: signed-in customer accounts open `/customer/home`, `/customer/products`, `/customer/services` and the other shop URLs. Staff `/customers` stays the customer list. [Testing](TESTING.md#latest-customer-route-checks)
- Unique style: login, dashboard, customer shop and Express Saloons share IBM Plex Sans, a compact type scale, one tile treatment and the teal brand color. [Testing](TESTING.md#latest-unique-style-checks)
- Names and links: lists show store, business, customer and currency names, highlight brands, categories, master products and discounts, add filters, and link names to the next screen. [Testing](TESTING.md#latest-name-highlight-filter-and-link-checks)
- Layout: dashboard and customer shop headers stay fixed while page content scrolls. Titles use compact type. List screens page collections with a stable pager. [Testing](TESTING.md#latest-pagination-and-stable-list-layout-checks)
- Layout history: [Testing](TESTING.md#latest-layout-and-scroll-checks)
- Catalog menu: System Admin still sees Product catalog and Service catalog. Business and store users open those pages from the store offering lists. [Testing](TESTING.md#latest-catalog-menu-checks)
- Latest recorded checks: 79 focused backend tests and 252 dashboard tests for the package-window and disabled-employee fixes. The last full backend suite remains 937 tests after the upstream merge, and the last dashboard production build remains `4fd812b`. [Testing](TESTING.md#latest-package-window-checks)
- Committed: professional pricing, service add-ons, package staff, customer rebooking, membership history and visit feedback. [Testing](TESTING.md#latest-visit-feedback-checks)
- Committed: catalog filters and activity insights on the store offering pages. [Testing](TESTING.md#store-offering-filters-and-insights)
- Committed: business analytics on the dashboard, `/reports` and the Business and Store pages. [Testing](TESTING.md#business-analytics)
- Open verification: live paid pickup refund, live customer service rep walk-in completion, customer purchase history after V57, platform GST settings and a taxed GST sale, captured gateway payment, hosted CI, staging and production rollout.
- Committed: customer relationship pages with bookings, subscriptions, payments, chat alerts and coupon assignment. [Pages](TESTING.md#customer-relationship-pages) · [Activity](TESTING.md#customer-bookings-subscriptions-and-payments) · [Chat](TESTING.md#chat-notifications-and-unread-counts) · [Coupons](TESTING.md#customer-coupon-and-promotion-assignment)
- Committed: staff home delivery, store staff navigation, the shared date filter and the store orders layout. [Delivery](TESTING.md#staff-home-delivery) · [Staff](TESTING.md#store-staff-navigation-and-single-store-scope) · [Dates](TESTING.md#shared-date-filter-and-readable-statuses) · [Store orders](TESTING.md#store-orders-layout)
- Committed: lot stock value. [Testing](TESTING.md#lot-stock-value)
- Committed: Manage Lots group summaries, combined cost and sales dialog, sorting and filter fixes, and product lot counts. [Lots](TESTING.md#manage-lots-group-summary) · [Lot count](TESTING.md#product-lot-count)
- Committed fix: store page Products, Services and Inventory use live data. Personnel and Customers now use live data too. [Checks](TESTING.md#store-catalog-and-inventory-tabs) · [People](TESTING.md#store-personnel-and-customers-tabs)
- Committed fix: store page Promotions and Alerts use live data, and mock Expenses and Suppliers tabs are hidden. [Checks](TESTING.md#live-store-page-tabs)
- Committed fix: the store Appointments tab follows the booking lifecycle. [Checks](TESTING.md#store-appointments-tab)
- Committed fix: gateway payments can be completed only through provider verification, and late webhooks cannot reverse a settled payment. [Checks](TESTING.md#gateway-confirmation-guard) · [Webhooks](TESTING.md#webhook-status-ordering)
- Committed fixes: GST validation messages, store-scoped HSN/SAC lookup and offering-first service pricing. [Checks](TESTING.md#owner-gst-screens-and-service-pricing)
- Committed fixes: lot receipt status filtering, package pricing in lot receipts, and customer cancellation of a prepaid walk-in booking. 67 focused backend tests and dashboard typecheck and lint passed. [Gap analysis](GAP_ANALYSIS.md#source-findings-from-the-2026-12-28-context-refresh)

Current pending tasks and next implementations are in [NEXT_PLAN.md](NEXT_PLAN.md). Current completed, partial, pending and deferred feature status is in [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md). Professional pricing, service add-ons, package staffing, rebooking, membership history, visit feedback and store delivery fees are completed. Local `clapp` is at V70.

### Salon staff availability

Shifts, leave and service eligibility are implemented for store employees. Local Flyway V62 applied. Local Chrome verified `/scheduling` rota edits and customer Meat Cutting slots that respected the owner morning shift and eligibility. [Testing](TESTING.md#salon-staff-availability)

### Shared modules

The remaining shared gaps now have a cash-first first slice. Customer slots use store hours, holds and a waitlist. Staff can manage quotes, serials and job cards, and view a branch report. Customers receive notices and can approve quotes and estimates. Local Flyway V61 applied. Local Chrome verified the staff pages and customer Updates. A follow-up pass transferred a serial from Karmanghat to LBNagar and delivered the reminder for tomorrow's confirmed booking. [Testing](TESTING.md#shared-modules)

### Customer home delivery

Customer product checkout can place a cash-on-delivery order for a linked store or another active DELIVERY store. Placement writes ORDER_ACCEPTED. Staff move it through the delivery steps, record cash and mark it DELIVERED. Local Chrome on temporary NVC stock placed Order #1, recorded cash, completed DELIVERED and reloaded the customer purchase. A follow-up pass verified SellerCart cart delivery and unlinked LBNagar discovery and placement. [Testing](TESTING.md#customer-home-delivery)

### Online/remote booking

ONLINE bookings are implemented for customer and staff placement, cash pay now or after completion, SESSION_* staff progress and an optional meeting link. Focused tests passed. Local Chrome booked Meat Cutting Service ONLINE, hid the saved meeting link until confirmation, advanced the session through BOOKING_CLOSED, and charged ₹500.00 cash on completion. A follow-up pass placed a staff ONLINE walk-in with Pay now, finished a session with no meeting link, and booked a prepaid subscription ONLINE visit that consumed the remaining visit. A later pass signed in a sold-seat customer, booked that prepaid visit ONLINE from Subscriptions, kept purchases at the subscription sale, and showed the remaining visit as 0 left. [Testing](TESTING.md#online-remote-booking)

### Lifecycle and payment statuses

Order, booking and payment now use separate ClApp status lists. POS placement writes ORDER_ACCEPTED, pickup placement writes READY_FOR_PICKUP, and payment writes PAYMENT_PENDING or PAYMENT_COMPLETED. Local Flyway V57 remapped existing Kavya rows. Chrome verified Orders, POS Orders and Bookings. [Testing](TESTING.md#lifecycle-and-payment-statuses)

### Orders list filters

`/orders` filters by Today, Yesterday, Last week, Last 7 days, Last month, This month, This year and a custom range, with lifecycle status tabs for Order placed, Order accepted, Ready for pickup, Pickup completed, Completed, Delivered, Cancelled and any other status present. The list is sorted latest first. Chrome on Kavya verified those filters on desktop and a 390px viewport. [Testing](TESTING.md#orders-list-filters)

### Walk-in pay-at-booking

Walk-in New Booking can collect cash now or after completion. Local Chrome on Kavya paid booking 25 at create, completed it on the same order with Invoice #19, refunded cancelled prepaid booking 26, and charged booking 27 only on completion. Booking completion accepts `booking.update`. No live customer service rep account was available. Temporary rows were removed. [Testing](TESTING.md#walk-in-pay-at-booking)

### Dashboard audit view

`/audit-events` lists durable audit rows for `user.read`. Chrome on Kavya showed the owner login and booking writes. [Testing](TESTING.md#dashboard-audit-view)

### Business capabilities

[Capability engine](CAPABILITIES.md) implemented for seven switches and one duration setting. Isolated MySQL and API checks passed. Local Flyway V55 and V56 applied. Chrome on Kavya verified `/capabilities` on desktop and a 390px viewport, including lot disable, inherit restore and a temporary duration override. [Testing](TESTING.md#business-capabilities)

### Seller Web Push

V54 and persistent local development signing keys active. Chrome recorded order and booking notifications with the dashboard backgrounded and closed on localhost port 5174 using the main backend. Port 5173 retains its own permission. Temporary data removed. [Configuration and rollout](../../ClappN/docs/SELLER_WEB_PUSH.md).

### Seller alerts and subscription visits

Seller bell reads the saved V55 inbox. Chrome on Kavya verified persistence, read and clear. Temporary booking and inbox rows were removed. Visible tabs still refresh every 10 seconds and on focus.

### Responsive marketplace

Active subscription verified in desktop Chrome and a 390px viewport. All 11 checked tables matched after cleanup. Responsive Clapp marketplace verified in desktop Chrome and a 390px Chrome viewport. Test records removed and 24 tables matched their pre-test contents.

### [Customer marketplace](TESTING.md#customer-marketplace)

Local V53 applied, seller ratings and cart checkout verified via API. Dashboard suite passed. Desktop Chrome marketplace flows passed with temporary data removed.

## Customer dashboard

[Customer browser verification](TESTING.md#customer-browser-verification) passed after correcting appointment dates. Temporary records removed. [Pickup cancellation](TESTING.md#pickup-cancellation) passed in local Chrome: the owner cancelled unpaid pickup 53, and the customer saw Cancelled after reload. [V52 cash pickup refunds](TESTING.md#paid-pickup-refund) verified via API and component tests. Local Chrome placed and paid pickup 52. The owner refund button stayed disabled without `order.refund`. Refund confirmation and the customer refunded row remain pending. [Staff pickup](TESTING.md#staff-pickup) passed in Chrome with separate cashier and customer logins. Cleanup verified.

[Maven resource copying](TESTING.md#maven-resource-copying) recovered locally. Port 9090 released.

[Individual price changes](TESTING.md#individual-price-changes) passed for both Express sales. All 21 table dumps matched after cleanup.

[Historical POS prices](TESTING.md#historical-pos-prices) passed at both Express branches. Cleanup matched 21 table dumps.

[Two-store POS sales](TESTING.md#two-store-pos-sales) passed through payment, completion, receipt and invoice PDF. Test data removed.

[POS price priority](TESTING.md#pos-price-priority) verified in Chrome at both Express branches through cart totals.

[Store product selling price](TESTING.md#store-product-selling-price) verified in Chrome across two branches.

Service duration edits fixed. [JPA persistence checks](TESTING.md#service-duration-edits) passed.

Store Offered Products, Store Offered Services and Packages show configuration issues. Manage Products and Manage Services do not display the indicators. [Chrome verification](TESTING.md#catalog-error-indicators) and [store edit checks](TESTING.md#store-edit-warnings) passed.

Express Saloons is provisioned locally. [Import checks](TESTING.md#express-saloons-local-import) cover the owner and both stores. Eight packages await terms.

[Mixed currency reports](TESTING.md#mixed-currency-reports) verified in Chrome on active dashboard, POS and store reporting views. Local Chrome later confirmed expanded lot receipts. `/customers` Total Orders now matches completed-order spend.

[Mixed currency store metrics](TESTING.md#mixed-currency-store-metrics) verified in Chrome with separate INR and GBP totals and averages. Temporary data removed.

[Store revenue by currency](TESTING.md#store-revenue-by-currency) uses GET /api/stores/{storeId}/metrics. Each of todayByCurrency, lastSevenDaysByCurrency and monthByCurrency groups totals and counts by saved currency for settled sales (`COMPLETED`, `PICKUP_COMPLETED`, `DELIVERED`). Legacy scalar revenue fields cover only the current currency.

[GBP cash sale](TESTING.md#gbp-cash-sale) verified through payment, thermal receipt and generated invoice PDF after switching workspaces. Test rows removed.

[Two-store currency switching](TESTING.md#two-store-currency-switching) passed in Chrome on POS, Products and Services. Historical INR records and cleanup verified.

[Edit Store country selection and persistence](TESTING.md#edit-store-country-picker) verified in Chrome. Store edits preserve the original creator.

[Store currency](TESTING.md#store-currency) implemented and committed. Local V50 applied and historical currency checked. [Browser verification](TESTING.md#local-v50-verification) passed for INR to GBP and back on one store.

[Brand-only edits](TESTING.md#brand-only-edits-without-minimum-cost) on existing services with no minimum cost preserve the missing cost.

[Category navigation and service brands](TESTING.md#category-navigation-and-service-brands) passed automated checks. Local V49 migration and [Chrome catalog checks](TESTING.md#local-v49-catalog-check) passed. [Service brand save, reload, replacement and clearing](TESTING.md#service-brand-persistence) passed.

Staff can book home visits. Services can be in-store, home, or both. Local Chrome on Kavya created walk-in home booking #9 with a ₹150.00 invoice, blocked an overlapping employee slot, completed subscription home booking #10, and still created in-store subscription booking #11. [Testing](TESTING.md#staff-home-visits)

Phase 1 extra seats, renewal and booking quota errors are verified. Local Chrome on Kavya added Ramu to Flexible Package #2, showed the exhausted Alterations error on New Booking, and renewed Kavya Care Monthly into subscription #3 with a ₹2,000.00 invoice. [Testing](TESTING.md#subscription-renewal-extra-seats-and-booking-quota-errors)

One booking can request more than one service, with or without a subscription. Local Chrome on Kavya completed walk-in booking #7 for Alterations and Saree Pico with Invoice #4 for ₹230.00, and completed subscription booking #8 for Dress Stitching and Alterations with the Flexible Package sale invoice. Walk-in cash can be recorded at booking or after completion. [Testing](TESTING.md#walk-in-pay-at-booking)

Completing a booking now attaches an invoice. Subscription visits reuse the subscription sale invoice. Walk-in visits create a cash service invoice. Local Chrome on Kavya completed booking #5 with Invoice #2 and booking #6 with Invoice #3 for ₹80.00. [Testing](TESTING.md#booking-invoice-after-completion)

Booking lists and details now show customer name, service name and assigned staff name. Local Chrome on Kavya listed Ramu with Alterations or Saree Pico, and booking #5 showed Praveena. Thumbnails are deferred. [Testing](TESTING.md#booking-customer-service-and-staff-names)

The New Booking window now uses the store name, customer search or create, staff search, and the selected customer's subscribed services. Local Chrome on Kavya found Ramu by name and phone, listed Kavya Care Monthly services, created booking #5, and created a missing customer from the same form. [Testing](TESTING.md#booking-form-names-and-search)

Subscription package create now offers ready packages and a Flexible Package. The list shows each package with Sell this package, and Sell Subscription picks from that list. Local Chrome on Kavya saved Flexible Package and opened it for sale without recording the cash sale. [Testing](TESTING.md#subscription-package-create-options)

Store subscriptions can be packaged, sold for cash, and used for in-store bookings with shared visit quotas. Local Chrome on Kavya sold Kavya Care Monthly, completed one Alterations visit, restored a cancelled visit, consumed a no-show visit, blocked a further Alterations booking at 0 remaining, and completed an unlimited Saree Pico visit. Ordinary `/packages` and POS package checkout still worked. Renewal and extra-seat assignment were later verified on Kavya. [Testing](TESTING.md#subscription-renewal-extra-seats-and-booking-quota-errors)

Sold packages now show the included products, services and quantities on the order and invoice. Local Chrome on Kavya placed cash order 6 for Hair Care Combo and generated invoice 1. Both listed 2× Tic-Tac Hair Clips and 1× Alterations. [Testing](TESTING.md#order-and-invoice-package-contents)

POS now lists active store packages with products and services. Local Chrome on Kavya found Hair Care Combo, added it at ₹210.00, and the server preview payable was ₹210.00. A cash package order was later placed and invoiced as order 6. [Testing](TESTING.md#pos-package-sales)

Package create and edit hide the catalog until a search, then populate matching products and services for multi-select. Local Chrome on Kavya searched `hair`, added two products together, then added Alterations from a service search. [Testing](TESTING.md#package-search-multi-select)

The Add Store Service dialog now requires minimum cost, selling price and MRP. Local Chrome on Kavya verified the fields, catalog prefill and a Saree Pico add with minimum cost 30. [Testing](TESTING.md#store-offered-service-add-prices)

Catalog services now store minimum cost, MRP and selling price. Package purchase cost includes service minimum cost. Package creation searches store offerings by store and business catalog names and uses Show as product, service and package checkboxes. Local Chrome on Kavya verified Alterations minimum cost ₹40, Hair Care Combo purchase ₹82, package search and catalog checkbox display. [Testing](TESTING.md#service-min-cost-and-package-catalog-flags)

Packages now support product and service quantities, suggested pricing, totals, expiry and a review notice when component prices change. Matching packages appear on the store product and service catalogs. Local Chrome on Kavya verified create, search, totals, catalog display and the price-review notice. [Testing](TESTING.md#package-items-pricing-and-catalog)

Store Offered Products, Manage Lots and Product Details now show total, blocked, sold and remaining stock. Focused dashboard checks passed, and local Chrome on Kavya later confirmed those stock columns. [Testing](TESTING.md#store-offered-product-and-lot-stock)

Manage Lots and Product Details hide purchase cost behind an info icon. Add Lot links quantity, purchase cost and entire lot price. Lot rows show completed-sales receipts and a quantity-by-price history dialog. Focused backend tests and dashboard typecheck, lint and purchase-math tests passed. Local Chrome on Kavya later confirmed the lot columns and receipt dialog. [Testing](TESTING.md#manage-lots-columns) [Testing](TESTING.md#lot-purchase-cost-and-sales-received)

The lot Edit Price dialog now changes MRP and selling price. Manage Lots labels purchase cost, MRP and selling price separately. Local Chrome on Kavya verified the Black Bead Chains lot dialog and restored MRP 199. [Testing](TESTING.md#lot-mrp-in-price-dialog)

Manage Lots, Store Offered Products, Product Details and Store Offered Services now expose lot selling-price change, service MRP and selling-price change, and selling-price history. Local Chrome on Kavya verified those screens and restored the original Alterations and Hair Rubber Bands prices. [Testing](TESTING.md#lot-service-price-and-history)

POS checkout now offers cash, Razorpay and Stripe. Gateway orders stay pending until provider evidence is verified. Local Chrome placed a pending Razorpay order; captured payment still needs sandbox keys. [Testing](TESTING.md#cash-and-gateway-checkout)

GST compliance for cash POS is implemented: platform TCS configuration, seller GSTIN and taxpayer type, HSN/SAC, place of supply, seller invoice snapshots and TCS settlement. Local backend applied V40. Signed-in GST screens and a live sale were not verified after local admin sign-in failed. [Testing](TESTING.md#gst-compliance-flow)

Cash-first role grants are aligned. Cashier POS can read services and stock. Business owner can manage promotions. Store manager can add products and set a first lot price. `STORE_ADMIN` is seeded. Live Thorough Test Business checks and local Chrome matched those grants. The store-admin fixture account is still unprovisioned. [Testing](TESTING.md#cash-first-role-grant-alignment)

Durable audit now records authentication, denials and mutating API actions, including login, customer create, price change, cash, completion and invoice generation. Live Thorough Test Business checks retrieved those rows and confirmed cashier lot transactions store the cashier user id. STORE_ADMIN was seeded later, and `/audit-events` now lists these rows. [Testing](TESTING.md#durable-mutation-audit)

Catalog products, catalog services and product lots can store an optional MRP. Product and service surfaces show MRP and a discount percent against the current selling price. Local Chrome on Kavya Traders verified catalog MRP, lot MRP and the offering and POS product display. [Testing](TESTING.md#catalog-and-lot-mrp)

The dashboard sidebar shows only menu items the signed-in account can open. Manage Products and Manage Services preselect the business types of the signed-in user’s assigned stores. Catalog multi-select for business types, categories and brands is implemented on those screens. Local Chrome verified create, edit, filters and the Retail Store default for Kavya Traders. [Testing](TESTING.md#assigned-store-business-type-defaults)

Dashboard POS recovery implemented with [automated coverage](TESTING.md#pos-session-recovery). Local Chrome on Kavya restored cart, billing and unpaid cash after a live store switch.

## ASSESS-701 · Readiness assessment · 2026-12-09

Assessed clean application revisions: ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` and dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea`. The 21 catalogued capabilities are the audited inventory. The owner subsequently approved a cash-first MVP covering 13 capability IDs with defined sub-scopes. No percentage was assigned. [Feature coverage](FEATURE_COVERAGE.md) · [Approved MVP scope](MVP_SCOPE.md)

### Assessment criteria

- Functional implementation requires an active entry point and the relevant service, contract, persistence and lifecycle behavior.
- Integration requires matching frontend/backend contracts, permission and scope behavior, and accurate user-visible results.
- Runtime verification requires recorded checks at the paired revisions, against the approved role and data conditions. Partial unit evidence is recorded independently.
- Release readiness requires the approved workflow checks, tenant isolation and payment integrity, reproducible test and build evidence, and a verified staging deployment with schema and rollback evidence.

### Evidence and release disposition

- **Backend functional coverage:** The main business, store, employee, catalog, inventory, order, payment and invoice components exist. The source review identified gaps in creation authorization, tenant attribution, manual inventory reconciliation, settlement confirmation, and booking lifecycle enforcement. Targeted checks passed in multiple slices. Several existing test fixtures failed or errored. [Backend assessment](BACKEND_ASSESSMENT.md) · [Testing](TESTING.md)
- **Frontend functional coverage:** Active routes cover the main operational areas. The root dashboard type-check, all 39 configured Vitest tests, and the production build passed locally on the reviewed checkout with pending edits. Browser behavior and accessibility remain unverified. [Frontend assessment](FRONTEND_ASSESSMENT.md) · [Testing](TESTING.md)
- **Integration and workflow readiness:** Twenty-one capabilities were mapped at source depth, and none was verified end to end. Checkout places orders and handles discount mismatch, but settlement, payment lookup, refund feedback and invoice display have gaps. Onboarding, catalog, stock, customer, booking and account flows also have scoped contract or policy gaps. [API/UI mapping](API_UI_MAPPING.md) · [Gap analysis](GAP_ANALYSIS.md)
- **Security readiness:** DEV-002 removed credential logs and added onboarding authorization, store ownership checks, scoped delegation, employee cache isolation and workspace header pairing. Business, store, employee and membership writes check action permissions in the relevant business. Authenticated tenant verification and existing grant policy remain open. [Backend assessment](BACKEND_ASSESSMENT.md) · [Frontend assessment](FRONTEND_ASSESSMENT.md)
- **Deployment readiness:** Backend CI declares compile, unit and PostgreSQL thorough checks, with a separate manually triggered staging smoke workflow. Frontend CI declares install, lint, test and build. This review verified the definitions and local results only. Paired CI outcomes, fresh and upgrade migrations, staging smoke and rollback remain open. [Backend CI](../../ClappN/.github/workflows/ci.yml) · [Staging smoke](../../ClappN/.github/workflows/staging-smoke.yml) · [Dashboard CI](../../clapp-dashboard/.github/workflows/ci.yml)
- **Production disposition:** Release approval is pending. The cash-first P0 work covers tenant boundaries and onboarding credentials, explicit cash handling, and a verified paired deployment. Gateway settlement and provider refunds are deferred. [Development roadmap](DEVELOPMENT_ROADMAP.md)
- **Cash-first checkout:** DEV-003 wired pending placement, explicit cash receipt and separate paid completion into POS. DEV-005 added cancellation messaging, restricted invoice issuance to paid, completed orders and moved PDF downloads onto the shared authenticated client. Live paired verification remains pending. [Frontend assessment](FRONTEND_ASSESSMENT.md#dev-005--invoice-pdf-transport)

### Comparison with the owner's estimate

The source evidence supports that the backend has substantial workflow implementation and that the dashboard has gaps in active integration. The frontend also has a working production bundle and source-level wiring across the core routes. The available evidence cannot validate the estimate of roughly 90% backend completion or quantify the difference between the two applications. Both need approved acceptance criteria and runtime evidence before a numeric readiness claim.

## Customer membership history

2026-12-29 · Customer membership history verified on isolated V68 with backend 96ffea1 and dashboard bcd1f82. The main database remains on V66. No additional migration is needed for this feature beyond the existing V67 and V68 upgrade.

## Completed visit feedback

2026-12-29 · Customer visit feedback verified on isolated V69 with backend 6a6896c and dashboard 1155ee8. Main local database remains V66. V67 through V69 are required for the current build.

## Local V69 integrated verification

2026-12-29 · Main local Clapp upgraded to V69 at backend 6a6896c and dashboard 1155ee8. Backend 9090 and dashboard 5173 running. 2026-12-29 · Package rebooking and disabled employee fixes verified on an isolated V69 copy at backend d3e3037 and dashboard 2c4e85b. Main backend 9090 restarted and dashboard 5173 responding. No migration required.
