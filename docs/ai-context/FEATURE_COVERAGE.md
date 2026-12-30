# Feature coverage

Current completed, partial, pending and deferred status for each feature is in [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md). Update that annexure whenever a feature is completed.

### PostgreSQL development bootstrap

Local development now uses a fresh PostgreSQL `clapp` database. Flyway V1 creates the schema, V2 installs seller notification triggers, and V3 loads configuration seed data. Business types, categories, brands, roles, permissions and role-permission grants are present. Businesses, stores, orders, invoices and general user accounts were not imported. [Testing](TESTING.md#latest-postgresql-development-cutover-checks)

### POS customer credit

POS checkout still defaults to Cash. When Customer credit is enabled, a saved customer can be sold on CREDIT. Recording the credit receipt marks the order paid, adds the sale to the customer ledger, and lets the sale complete and invoice. Customer detail shows outstanding, recent credit entries and a repayment. Guest checkout cannot use credit. A printable customer credit statement is still absent. [Testing](TESTING.md#latest-pos-customer-credit-checks)

### Public Clapp website

Design 1 in `websites/1` on port 5174, design 2 in `websites/2` on port 5176 and website 3 in `websites/3` on port 5177 show how a business benefits from Clapp, list the tools behind those benefits, show Launch pricing as open now, publish usage guides and promotions, and share page links. Website 3 can show regular or detailed content and Harbor, Linen, Ink or Grove. Clapp admin publishes the website 3 theme, content mode, and whether visitors may switch those choices. Create account loads public business types and creates the business with its owner. Sign in stays on the dashboard. Official Facebook, Instagram and YouTube URLs stay unset until they are added. [Testing](TESTING.md#latest-website-3-checks)

### Account emails and password recovery

Register, admin user create and a new business-owner account send an account-created email. A new employee account receives an invite with a temporary password and must set a new password on first login. Login, `/forgot-password` and `/reset-password` complete a reset. User management, employee management and store Personnel can send a reset email. User enable or disable and employee activate or deactivate send status emails. [Testing](TESTING.md#latest-account-email-checks)

### Header width

Customer shop and signed-in dashboard bodies stay within the header width. [Testing](TESTING.md#latest-header-width-checks)

### Dark theme tiles

Dark theme tiles on the dashboard, permission pages, Express Saloons and the customer catalog use `#1b24219e`. Search fields and dialogs stay solid. [Testing](TESTING.md#latest-dark-theme-tile-checks)

### Permission pages

`/user-role-permissions` shows a person’s assigned role and allowed actions in plain language. `/privileges` shows each role’s grants as readable checkbox rows. [Testing](TESTING.md#latest-permission-page-checks)

### Translucent dark gray backgrounds

Dark theme gray and remapped white backgrounds use `#31403b52`. Search fields stay solid. Light theme backgrounds stay unchanged. [Testing](TESTING.md#latest-translucent-dark-gray-background-checks)

### Store page order lists

Store page Recent Activity, Orders and Sales show the latest order first. [Testing](TESTING.md#latest-store-page-order-list-checks)

### Translucent dark tiles

Dark dashboard tiles and cards use a translucent fill. Search fields and dialogs stay solid. Light theme tiles stay cream. [Testing](TESTING.md#latest-translucent-tile-checks)

### Header and Craftline bar

The dashboard header and the Craftline sidebar bar use the same height and the sidebar color. A vertical line separates the sidebar from the header and the page. [Testing](TESTING.md#latest-header-and-craftline-bar-checks)

### Dark theme dividers

Dark theme horizontal lines and list dividers use a semi-transparent rule. [Testing](TESTING.md#latest-dark-theme-divider-checks)

### Business list description

The `/businesses` list shows contact, operating hours and address. Description stays off the list until the info icon is opened. [Testing](TESTING.md#latest-business-list-description-checks)

### Catalog search

Product, service, package and subscription forms save optional search names. Customer, staff, POS and package search match every typed word, including another script and a search name that differs from the selling name. [Testing](TESTING.md#latest-catalog-search-checks)

### Prescription upload on orders

A store can enable or disable prescription upload. When it is enabled, POS and customer checkout can attach an optional prescription ID, an optional image or PDF, or both. The order keeps those values, and order detail shows them for dispensing. When the switch is off, checkout rejects prescription details. [Testing](TESTING.md#latest-prescription-upload-checks)

### Store location and offerings

Store create requires the store location, area, city, state and country. Latitude and longitude stay optional. The form records products, services and packages, shows the related capabilities, and leaves optional capabilities on Configure later. [Testing](TESTING.md#latest-store-location-and-offering-checks)

### Dark theme readability

Dark theme keeps names, prices, statuses and actions readable on login, the customer shop, Express Saloons and the signed-in dashboard. Notifications, employee initials, lot chips, catalog filters and catalog prices stay visible. Login asks for the account email. [Testing](TESTING.md#latest-dark-theme-checks)

### Customer catalog scroll

Catalog filters stay aligned under the fixed shop header while the catalog scrolls. [Testing](TESTING.md#latest-customer-catalog-scroll-checks)

### Customer discount and product labels

Customer catalog offers include MRP. Product and service tiles show the store name, brand, discount, seller rating, price and MRP. Category and master-product labels stay off the customer product display. Category filters remain in the sidebar. [Testing](TESTING.md#latest-customer-discount-and-product-label-checks)

### Category and brand highlight text

Category and brand highlights are small colored text with no pill border. On the customer catalog they filter by that category or brand. [Testing](TESTING.md#latest-category-and-brand-highlight-checks)

### Catalog tile shadow and list or grid

Customer catalog tiles use a surface fill and box shadow. Products, Services, Wishlist and seller catalogs offer Grid and List. Large screens start in grid. Screens at 940px or narrower start in list, and the shopper can switch either way. [Testing](TESTING.md#latest-customer-catalog-layout-checks)

### Compact customer catalog tiles

Customer product and service tiles use a smaller square image and six columns on a wide screen. **Add to cart** and **Order for pickup** stay on the tile. The cart adds items, updates quantity, removes lines and survives reload. [Testing](TESTING.md#latest-customer-tile-and-cart-checks)

### Selected status tabs

`/deliveries` and `/orders` keep the selected status tab label readable on the brand fill. [Testing](TESTING.md#latest-selected-status-tab-checks)

### Customer shop routes

CUSTOMER or GUEST accounts open `/customer/home` after login from `/` or `/home`. Each shop section has its own URL: `/customer/products`, `/customer/services`, `/customer/sellers`, `/customer/purchases`, `/customer/bookings`, `/customer/updates`, `/customer/wishlist`, `/customer/cart` and `/customer/subscriptions`. `/customer` redirects to `/customer/home`. Staff `/customers` stays the customer list. [Testing](TESTING.md#latest-customer-route-checks)

### Unique type, tiles and brand style

Login, the dashboard, the customer shop and Express Saloons share one compact type scale, one tile treatment and the teal brand color. Signed-in pages share one content width and the shared page header. Store and business detail use cream tiles. Business directory and detail show the store type name. The shell header holds the Dark/Light control. POS checkout uses that width, the shared page header and cream product tiles with readable names and prices. Dark mode remaps leftover gray text onto the shared ink and muted colors. [Testing](TESTING.md#latest-unique-style-checks)

### Names, highlights, filters and links

Dashboard lists show store, business, customer and currency names, highlight brand, category, master product and discounts, add missing filters, autofill workspace filters, and link names to the next screen with a shared back link. [Testing](TESTING.md#latest-name-highlight-filter-and-link-checks)

### Pagination and stable list layout

List screens page collections with a shared pager that stays visible, sticks to a reserved list frame, and returns to the first page when filters change. [Testing](TESTING.md#latest-pagination-and-stable-list-layout-checks)

### Layout, compact type and body scrolling

The dashboard sidebar and top header stay fixed while page content scrolls. Page titles use compact type, and each page keeps its own layout. [Testing](TESTING.md#latest-layout-and-scroll-checks)

### Catalog menu placement

System Admin still sees Product catalog and Service catalog in the sidebar. Business and store users open those pages from Store Offered Products and Store Offered Services. [Testing](TESTING.md#latest-catalog-menu-checks)

### Visit feedback, membership history and rebooking

Customers can rate a completed visit, review previous membership terms and book again from a completed visit. Package rebooking keeps the full service window, and customer employee lists exclude disabled accounts. [Feedback](TESTING.md#completed-visit-feedback) · [History](TESTING.md#customer-membership-history) · [Rebooking](TESTING.md#customer-rebooking) · [Package window](TESTING.md#package-window-regression)

### Package staffing and service add-ons

Staff can assign a professional to each package service. Paid bookings can add optional store-priced extras. Subscription redemptions exclude extras. Each store chooses whether those extras extend the visit or keep the parent duration. [Package staffing](TESTING.md#package-staffing) · [Add-ons](TESTING.md#service-add-ons) · [Add-on duration](TESTING.md#paid-add-on-duration)

### Professional pricing

`PROFESSIONAL_PRICING` controls professional rate editing and new booking quotes. Disabling it uses the regular service price. [Capabilities](CAPABILITIES.md)

### Store offering filters and insights

Store product and service pages filter by catalog category, brand and business type and show stat cards, today's activity and top sellers and bookings. [Testing](TESTING.md#store-offering-filters-and-insights)

### Business analytics

Managers with `store.metrics` see sales, orders, catalog, customer, payment, booking, geography and branch analytics on the dashboard, `/reports` and the Business and Store pages, and can export CSV or PDF. [Testing](TESTING.md#business-analytics)

### Professional selection on catalog booking

Customers can choose an available professional when booking a catalog service at stores that allow employee choice. [Testing](TESTING.md#professional-selection-on-catalog-booking)

### Service coverage and seller filter

Services can be offered to customers across a city, operating areas or a distance. Customers enter location preferences on the Services tab to find and book matching services from other stores. The catalog seller filter supports search and multiple selection. [Testing](TESTING.md#service-coverage-and-seller-filter)

### Store page tabs

The store page uses live data for Products, Services, Inventory, Personnel, Customers, Appointments, Orders, Promotions and Alerts. Orders use the same expandable order card as the customer page. Recent Activity, Orders and Sales list the latest order first. Expenses and Suppliers stay hidden until they have a backend. [Live tabs](TESTING.md#live-store-page-tabs) · [Catalog](TESTING.md#store-catalog-and-inventory-tabs) · [People](TESTING.md#store-personnel-and-customers-tabs) · [Appointments](TESTING.md#store-appointments-tab) · [Orders](TESTING.md#store-orders-layout)

### Customer coupon and promotion assignment

Business and store managers can assign an existing coupon or promotion to a customer for one store with `coupon.assign`. [Testing](TESTING.md#customer-coupon-and-promotion-assignment)

### Customer bookings, subscriptions, payments and chat alerts

Customer activity includes bookings, subscriptions and order payment details. Chat shows unread counts and Seen status, and customer messages reach the seller inbox. [Activity](TESTING.md#customer-bookings-subscriptions-and-payments) · [Chat](TESTING.md#chat-notifications-and-unread-counts)

### Store staff navigation

Store staff see management pages only when they can manage that area, and single-store staff have their business and store applied automatically. Product and service catalogs open from the store offering pages. [Testing](TESTING.md#store-staff-navigation-and-single-store-scope) · [Catalog menu](TESTING.md#latest-catalog-menu-checks)

### Shared date filter and readable statuses

Dated lists share one date filter, and lifecycle statuses are shown as readable labels. [Deliveries](TESTING.md#shared-date-filter) · [Other screens](TESTING.md#shared-date-filter-and-readable-statuses)

### Lots

Manage Lots groups lots by product with summaries, cost, sales and stock value, sorting and filters. Product screens show lot counts. Lot receipts include settled pickup and delivery sales and split package revenue by component value. [Groups](TESTING.md#manage-lots-group-summary) · [Value](TESTING.md#lot-stock-value) · [Sorting](TESTING.md#manage-lots-sorting-and-filters) · [Link](TESTING.md#manage-lots-product-link) · [Count](TESTING.md#product-lot-count) · [Receipts](TESTING.md#lot-receipts-and-prepaid-booking-cancellation)

### Payment and GST safeguards

Gateway payments settle only through provider verification, and late webhooks keep settled payments intact. GST forms show validation messages and read HSN/SAC from the selling store. [Confirmation](TESTING.md#gateway-confirmation-guard) · [Webhooks](TESTING.md#webhook-status-ordering) · [GST](TESTING.md#owner-gst-screens-and-service-pricing)

### Customer relationship pages

Vendors see one customer's activity across the businesses and stores they manage, issue personal coupons, read ratings and chat. Customers see the same activity for each seller, redeem coupons in the pickup or delivery cart, rate purchases and deliveries, and chat. [Testing](TESTING.md#customer-relationship-pages)

### Staff home delivery

Staff can create home deliveries at POS or from an open order and manage them through delivery in the `/deliveries` queue, including cash on delivery. Customer-app deliveries use the same queue. [Testing](TESTING.md#staff-home-delivery)

### Salon staff availability

Staff can save professional shifts, leave and service eligibility on `/scheduling`. Customer slots and employee choice follow those rules, with store-hour defaults until the first shift is saved. Local Chrome listed the rota on NVC, Karmanghat and booked Meat Cutting Service only in the remaining eligible morning slots. [Testing](TESTING.md#salon-staff-availability)

### Shared modules

Customer slots follow store hours, with holds and a waitlist. Staff `/scheduling`, `/quotes`, `/serials`, `/job-cards` and `/branch-reports` cover the remaining shared gaps. Quotes keep versions, expiry, cash deposits and balances. Serials add unique identity, reservation, transfer history and lookup beside lot stock. Job cards cover intake, estimate, customer approval, status history and handover. Customer Updates lists notices, quotes, job cards and waitlist rows. Public storefront remains the existing customer catalog. Local Chrome verified the staff pages and the customer Updates tab on temporary NVC records. A follow-up pass transferred a serial between NVC stores and showed the next-day appointment reminder on Updates. [Testing](TESTING.md#shared-modules)

### Online/remote booking

Catalog and store services can be ONLINE. CustomerShop, subscription booking and staff New Booking can place an ONLINE appointment with no address. Staff advance SESSION_* statuses and can save an optional meeting link. Customer bookings show that link after confirmation. Focused tests passed. Local Chrome verified customer ONLINE placement, the meeting-link confirmation gate, staff SESSION_* progress and cash completion to BOOKING_CLOSED. A follow-up pass verified staff New Booking with Pay now, a session with no meeting link, and a prepaid staff subscription ONLINE visit. A later pass verified customer self-service subscription ONLINE booking from Subscriptions. [Testing](TESTING.md#online-remote-booking)

### Customer home delivery

CustomerShop and SellerCart can place cash-on-delivery product orders. Catalog offers include pickup, delivery, linked, delivery fee and delivery area flags. Stores set the fee and optional areas on `/deliveries`. Staff move these orders through the delivery steps, collect cash and mark them DELIVERED. A paid cash delivery can be refunded before it goes out. Local Chrome placed Order #1 from CustomerShop, recorded cash on delivery, completed DELIVERED and reloaded the customer purchase. A follow-up pass placed SellerCart Order #2 and unlinked LBNagar Order #3. [Testing](TESTING.md#customer-home-delivery)

### Lifecycle and payment statuses

Orders, bookings and payments now keep independent status lists. Pickup, in-store POS, in-store booking and home booking use the requested lifecycle names. Payment uses PAYMENT_* names. Chrome on Kavya showed paid pickup 52 as READY_FOR_PICKUP and PAYMENT_COMPLETED, and unpaid pickups as READY_FOR_PICKUP and PAYMENT_PENDING. [Testing](TESTING.md#lifecycle-and-payment-statuses)

### Orders list filters, walk-in payment and audit view

`/orders` filters by date and lifecycle status and sorts latest first. Walk-in bookings can be paid at booking or after completion. `/audit-events` lists durable audit rows. [Filters](TESTING.md#orders-list-filters) · [Walk-in payment](TESTING.md#walk-in-pay-at-booking) · [Audit](TESTING.md#dashboard-audit-view)

### Business capabilities

[Business capabilities](CAPABILITIES.md) covers type, business and store settings, per-operation checks, audited resets, workspace navigation and direct route gating. Chrome on Kavya verified `/capabilities` on desktop and a 390px viewport. Other modules retain existing behavior.

### Seller Web Push

V54 and persistent local development signing keys active. Chrome recorded order and booking notifications with the dashboard backgrounded and closed on localhost port 5174 using the main backend. Port 5173 retains its own permission. Temporary data removed. Tests cover registration, opt-out on logout, worker notification rendering and click routing with mocked browser APIs, fresh permission checks and expired endpoint removal.

### Seller alerts and subscription visits

Seller bell now uses the saved inbox. Chrome on Kavya showed a new booking alert, kept it after reload, marked it read on open, and hid it after Clear all and another reload. SellerAlerts.test.tsx covers saved unread rows, store filtering, disabled bookings, read, clear and later toasts. Earlier list-polling checks covered order and booking updates plus subscription visits.

### Responsive marketplace

Clapp product and service grids, seller comparison, searchable multi-select filters, sorting and mobile filter panel verified in Chrome. Active subscription verified in desktop Chrome and a 390px viewport. All 11 checked tables matched after cleanup. Physical device untested. On screens 1120px and wider, customer catalog list view shows two cards per row. Narrower screens keep one list column. [Testing](TESTING.md#latest-customer-catalog-list-layout-checks)

### [Customer marketplace](TESTING.md#customer-marketplace)

Home, Products, Services, Sellers and Cart in CustomerAppPage, each on a `/customer/...` URL. Seller means a linked store. CustomerShop groups branded products by normalized master name and brand set, otherwise by master ID. Legacy category status null remains visible. SellerCart shows personal purchase history and editable ratings. Product pickups check out by store. Service visits are scheduled individually. Cart quantities are scoped by user in tab session storage.

### [Paid pickup refund](TESTING.md#paid-pickup-refund)

Full cash refunds on paid, reserved customer pickups release stock and reverse redemptions transactionally. CustomerShop displays refunded amount and cancelled status. Completed orders and ordinary sales excluded.

## Customer dashboard

CustomerAppPage and CustomerShop provide linked store search, wishlist, purchases and booking summaries. CustomerCatalog and CustomerPickupService enforce the customer links. OrderManagementPage supports pickup cash collection, date and status filters, and latest-first sorting.

[Store product selling price](TESTING.md#store-product-selling-price) is copied from the catalog amount when the offering is created, unless the store changes it, and can be edited later when no priced lot takes priority. Lot prices remain editable in Manage Lots. Offerings with no lots sell at that stored price.

[Service duration edits](TESTING.md#service-duration-edits) persist after reload in isolated JPA testing.

Catalog error icons explain missing or invalid fields only on store offerings and retail packages. Business catalog rows have no error icon. The store checks use effective prices. Brand-only service edits remain available under existing rules.

[Express Saloons](TESTING.md#express-saloons-local-import) has 54 active in-store services per local branch. Pricing and package sales remain pending.

[Mixed currency reports](TESTING.md#mixed-currency-reports) separate revenue and averages by transaction currency. Unlabelled business revenue removed. Local Chrome confirmed expanded lot receipts and completed-order customer counts.

[Mixed currency store metrics](TESTING.md#mixed-currency-store-metrics) verified in Chrome with separate INR and GBP totals and averages. Temporary data removed.

[Store revenue by currency](TESTING.md#store-revenue-by-currency) uses GET /api/stores/{storeId}/metrics. Each of todayByCurrency, lastSevenDaysByCurrency and monthByCurrency groups totals and counts by saved currency for settled sales (`COMPLETED`, `PICKUP_COMPLETED`, `DELIVERED`). Legacy scalar revenue fields cover only the current currency.

[GBP cash sale](TESTING.md#gbp-cash-sale) verified through payment, thermal receipt and generated invoice PDF after switching workspaces. Test rows removed.

[Two-store currency switching](TESTING.md#two-store-currency-switching) passed in Chrome on POS, Products and Services. Historical INR records and cleanup verified.

- [Edit Store country picker](TESTING.md#edit-store-country-picker) supports mouse selection and keyboard navigation in Chrome.

- [Country-based currency](TESTING.md#store-currency) covers store assignment, workspace prices, POS, order and invoice history and gateway initiation. Currency conversion, region-specific taxes and mixed-currency reporting are outside this change.

- Existing services with no minimum cost support [brand-only changes](TESTING.md#brand-only-edits-without-minimum-cost). New services and other edits still require a cost.

- Staff can mark a service as in-store, home, or both, book a HOME visit with address and phone, assign an employee, and use `/home-visits`. Subscription quotas apply to home visits. Overlapping employee slots are blocked. [Testing](TESTING.md#staff-home-visits)

- Active subscriptions can add a remaining seat and renew for cash. New Booking shows remaining visits after reserved bookings and the backend quota or create error. [Testing](TESTING.md#subscription-renewal-extra-seats-and-booking-quota-errors)

- One booking can request more than one service. Walk-in completion invoices every selected service. A subscription booking reserves and consumes one visit per selected service. [Testing](TESTING.md#booking-multiple-services)

- Completing a booking attaches an invoice. A subscription visit reuses the subscription sale invoice. A walk-in visit creates a cash service invoice. [Testing](TESTING.md#booking-invoice-after-completion)

- A walk-in booking can collect cash at create or at completion. Cancel of a paid unfinished walk-in refunds that cash. Booking completion uses `booking.update` for cash, order completion and invoice. [Testing](TESTING.md#walk-in-pay-at-booking)

- Booking lists and details show customer name, service name and assigned staff name. Thumbnails are deferred. [Testing](TESTING.md#booking-customer-service-and-staff-names)

- New Booking fills the active store by name, searches customers by name or phone, can create a missing customer, searches staff, and lists the selected customer's subscribed services. [Testing](TESTING.md#booking-form-names-and-search)

- Subscription package create offers Monthly Care, Unlimited Care, Family Care and Flexible Package. The package list and Sell Subscription let the store pick a package directly. [Testing](TESTING.md#subscription-package-create-options)

- Stores can define subscription packages, sell them for cash, assign the buyer as seat 1, and book in-store visits against shared quotas. Cancel restores a visit. Complete and no-show consume a limited visit. [Testing](TESTING.md#store-subscription-packages)

- Sold packages list the included products, services and quantities on the order and invoice. [Testing](TESTING.md#order-and-invoice-package-contents)

- POS lists active store packages with products and services and can add a package to the cart at the package price. [Testing](TESTING.md#pos-package-sales)

- Package create and edit hide the catalog until a search, then populate matching products and services for multi-select. [Testing](TESTING.md#package-search-multi-select)

- Store Offered Services add requires minimum cost, selling price and MRP, prefilled from the catalog service. [Testing](TESTING.md#store-offered-service-add-prices)

- Catalog services store minimum cost, MRP and selling price. Package purchase cost uses product purchase cost and service minimum cost. Package creation searches store and business catalog names and uses Show as product, service and package checkboxes for catalog display. [Testing](TESTING.md#service-min-cost-and-package-catalog-flags)

- Packages collect store products, services, or both, with quantity, suggested price, totals, expiry and a review notice when component prices change. Packages appear on the matching store product or service catalog. [Testing](TESTING.md#package-items-pricing-and-catalog)

- POS checkout now offers cash, credit, Razorpay and Stripe. Cash stays the default. Credit requires a saved customer and records the sale on the customer ledger. Gateway settlement waits for provider evidence. Local Chrome placed a pending Razorpay order and showed the missing-key error. A captured provider payment was not run. [Testing](TESTING.md#latest-pos-customer-credit-checks) · [Testing](TESTING.md#cash-and-gateway-checkout)

- GST compliance now covers platform TCS settings, seller GST registration, HSN/SAC classification, in-store place of supply, seller invoice snapshots and TCS settlement. Signed-in dashboard and live sale verification remain open. [Testing](TESTING.md#gst-compliance-flow)

- Cash-first role grants now give cashier POS service and inventory reads, owner coupon management, store-manager catalog and first-price writes, and a seeded `STORE_ADMIN` role. Refund and invoice create stay off the cashier role. [Testing](TESTING.md#cash-first-role-grant-alignment)

- Durable audit records authentication, permission and scope denials, and mutating API actions. Accounts with `user.read` can list those events on `/audit-events`. Live Thorough Test Business checks covered login, logout, customer create, lot price, cashier sale, invoice, denials and lot `performedBy`. Chrome on Kavya listed the owner login and booking writes. STORE_ADMIN is not seeded. [Testing](TESTING.md#dashboard-audit-view)

- Live role validation covered business owner, business admin, store owner, store manager, cashier and business manager on Thorough Test Business. STORE_ADMIN is not seeded. [Testing](TESTING.md#role-permission-and-audit-validation)

- Catalog products, catalog services and product lots accept an optional MRP. Product and service lists, store offerings, Product Details and POS show MRP and a discount percent against the current selling price. [Testing](TESTING.md#catalog-and-lot-mrp)

- Manage Products and Manage Services accept multiple business types, categories and brands. Categories support hierarchy search, collapse and adding a child under a selected parent. [V49 checks](TESTING.md#category-navigation-and-service-brands) List filters match any selected value in a dimension. [Testing](TESTING.md#catalog-multi-select)

- [Store edit links](TESTING.md#store-edit-route) open the existing modal with store.read and store.update permission.

- POS restores unfinished sales per signed-in user, business and store. Pending payments require fresh tender. [Test scope](TESTING.md#pos-session-recovery)

- Workspace header shows named businesses and only their active assigned stores. A single store appears as text. [Verification](TESTING.md#workspace-switcher)

- POS Proceed to Payment automatically displays the server GST and payable breakdown before cash order placement. [Testing](TESTING.md#pos-payment-preview-breakdown)

- Immediate account and session revocation verified across account disabling, administrator revocation, logout and password change. The open dashboard signs out and old tokens cannot regain access after re-enabling the account. [Testing](TESTING.md#immediate-account-and-session-revocation)

- Employees with no active business memberships have a dedicated dashboard with personal Profile and access refresh. No unauthorized overview or workspace data requests were observed in the live lifecycle and reload checks. [Testing](TESTING.md#no-active-business-dashboard)

- Active-session membership suspension, deactivation, removal and reactivation verified with two businesses. Tenant access was removed immediately on the backend and the dashboard updated automatically; the enabled personal account remained available. [Testing](TESTING.md#active-session-employee-lifecycle-verification)

- Active-session permissions and store assignment changes automatically synchronize in the dashboard, including recovery when an active store is revoked. Chrome verified the role downgrade, POS workspace reload and role restoration using the same session. [Testing](TESTING.md#active-session-permission-and-workspace-synchronization)

- Business-level and store-level role changes were verified on the same employee across Business Admin, Store Manager, Business Manager and Cashier, including the return to the original assignment and permissions. [Testing](TESTING.md#employee-role-transitions-and-access)

- Store Manager and Cashier store assignments require at least one store. Form validation, API enforcement, successful assignment and list filters were verified locally. [Testing](TESTING.md#required-stores-for-store-managers-and-cashiers)

- Employees edit supports assigning multiple stores and restoring business-wide scope within the employee's business. Both transitions were verified through the form, list and filters against the local backend. [Testing](TESTING.md#employees-multi-store-edit-form)

- Employee role and store changes verified for business-wide and multi-store memberships. The list displays updated assignments, and its filters respect assigned roles, stores and business scope after edits and reloads. [Testing](TESTING.md#employees-role-and-store-assignment-changes)

- Manual discount authorization, fixed and percentage line/bill discounts applied after eligible promotions, mixed GST rounding, cash, inventory and invoices verified locally with and without promotions. [Testing](TESTING.md)


- Mixed-order GST (product extra/service included and product included/service extra) verified in local POS preview, payment, stock, invoice API, invoice tab and PDFs with a product-only coupon and bill promotion. [Testing](TESTING.md)


- Catalog GST defaults and POS prefill are implemented and verified with isolated MySQL V27 and Chrome, including product extra GST, service included GST, editable rates, discounts, cash and matching invoice PDFs. See [Testing](TESTING.md).


## ASSESS-601 · Scoped POS checkout

Baseline: clean dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` and ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd`. This checkpoint maps one cashier workflow. The acceptance checks are proposed pending confirmation of tender, fulfillment and invoicing policies. No completion percentage is calculated.

- **POS-001 · Place a scoped order — implemented but unverified.** A caller with `order.create` uses `/pos`. The backend checks store access, resolves prices, persists items and reserves product stock. Acceptance: an authorized cashier sees the saved order ID, authoritative totals and BLOCKED state, with matching reservations. Out-of-scope placement leaves persistence unchanged. Source and unit evidence exist. [Order trace](API_UI_MAPPING.md#pos-001--place-a-scoped-order)
- **POS-002 · Resolve discount differences — implemented but unverified.** Preview needs `coupon.read`. The checkout placement retry uses `order.create`. Acceptance: the UI shows server-calculated amounts and submits only a supported resolution for the same order. Check that invalid or ineligible discounts leave the order unsaved. Two client parsing tests passed. Browser and persistence verification are pending. [Discount trace](API_UI_MAPPING.md#pos-002--resolve-discount-differences)
- **POS-003 · Settle tender and show payment status — implemented but unverified for live capture.** Checkout offers cash, credit, Razorpay and Stripe. Cash stays the default. Cash records an explicit receipt. Credit requires a saved customer and records the sale on the customer ledger. Gateway orders stay pending until Razorpay or Stripe evidence is verified. Local Chrome recorded a Kavya credit sale and showed the tender choice, a pending gateway order and the missing Razorpay key error. A captured provider payment was not run. The order detail payment lookup still needs alignment. [Tender trace](API_UI_MAPPING.md#pos-003--settle-tender-and-show-payment-status)
- **POS-004 · Complete, cancel or refund — partially implemented.** Cash completion checks the recorded amount and has a dedicated cashier permission. Cancellation messaging now describes stock release. Paid reversal policy and authenticated verification remain open. Acceptance: permitted actions reflect backend lifecycle rules, inventory is released or sold once, and refund outcomes are communicated accurately. Depends on POS-001 and, for refunds, POS-003. Existing unit tests cover parts of each operation. [Lifecycle trace](API_UI_MAPPING.md#pos-004--complete-cancel-or-refund)
- **POS-005 · Generate and view an invoice — partially implemented.** Scoped generation and PDF download endpoints exist. Issuance checks recorded payment and completion. Order details renders the returned invoice immediately. Live PDF verification remains open. Acceptance: the generated invoice appears immediately with totals reconciled to the saved order and an authorized PDF download. Depends on POS-001 and the agreed invoicing policy. [Invoice trace](API_UI_MAPPING.md#pos-005--generate-and-view-an-invoice)

No POS capability in this checkpoint has verified end-to-end status. Role-scoped onboarding and other workflows remain pending.

## ASSESS-601 · Role-scoped onboarding

Same application revisions as the POS checkpoint. Acceptance checks are proposed pending approval of onboarding and delegation policy.

- **ONB-001 · Create a business and provision its owner — partially implemented.** The form and transactional backend flow exist. The public-facing application route requires authentication, while the create-specific permission is not active. Owner provisioning grants both an account-level role and a business membership role. Acceptance: only intended actors can provision a business; its owner gains exactly the agreed scope; no password is logged; failure leaves no partial records. [Business provisioning trace](API_UI_MAPPING.md#onb-001--create-a-business-and-provision-its-owner)
- **ONB-002 · Create a store under the business — implemented but unverified.** The active form requires a business and the backend checks create permission in that existing business. Store edits keep the owning business. Acceptance: an authorized actor sees a store linked to the selected business; a rejected request creates no store and shows a clear reason. Depends on ONB-001 or an existing accessible business. [Store provisioning trace](API_UI_MAPPING.md#onb-002--create-a-store-under-the-business)
- **ONB-003 · Assign an employee and record lifecycle — partially implemented.** The employee facade creates or reuses a user, writes membership/profile and provides history. The role selector requires a permissions catalog the operator may lack access to. The backend checks action permissions in the relevant business as well as role delegation and store ownership. Authenticated verification and provisioning rollback remain open. Acceptance: the assigned role and optional store belong to the selected business and are within the actor's delegation rights; failed assignments recover consistently; and activation, deactivation and changes appear in history. Depends on ONB-001 and on ONB-002 for store-specific roles. [Employee assignment trace](API_UI_MAPPING.md#onb-003--assign-an-employee-and-record-lifecycle)
- **ONB-004 · Enter the assigned workspace — partially implemented.** Login and the context endpoint populate the workspace switcher. Business and store selections are independently persisted and do not refresh server context in the traced switch path. Acceptance: subsequent reads/actions honor the selected valid assignment, refresh access consistently and never reuse employee data from another account. Depends on ONB-001 or ONB-003. [Workspace trace](API_UI_MAPPING.md#onb-004--enter-the-assigned-workspace)

## ASSESS-601 · Catalog-to-stock and promotions

Same clean application revisions as the POS and onboarding checkpoints. Acceptance checks are proposed pending catalog ownership, stock and promotion policy confirmation.

- **CAT-001 · Maintain the business catalog — partially implemented.** Product, service, category and business-type screens and clients exist. Manage Products and Manage Services now save and filter multiple business types and categories, and products also save and filter multiple brands. Both forms save optional search names, and catalog search matches every typed word. Some service and brand client methods differ from backend routes. Acceptance: permitted operators can create, list and update tenant-owned catalog records, distinguish platform templates, and see accurate success/error feedback. Verify each active action against an exposed API. Local Chrome verified multi-select create, edit and filters for one business owner. Both catalog screens also preselect the business types of that user’s assigned stores. [Catalog trace](API_UI_MAPPING.md#cat-001--maintain-the-business-catalog) · [Testing](TESTING.md#assigned-store-business-type-defaults)
- **CAT-002 · Offer a catalog item at a store — implemented but unverified.** Standalone offering editors save product and service rows. The backend checks store/business ownership and catalog compatibility. Acceptance: one authorized assignment appears in that store's offering list and in POS selection, with duplicate submissions handled consistently. Depends on CAT-001 and ONB-002. Bulk assignment UI wiring remains unknown. [Offering trace](API_UI_MAPPING.md#cat-002--offer-a-catalog-item-at-a-store)
- **CAT-003 · Price and stock a store offering — implemented.** Lot, inventory and pricing screens or clients are present. Manage Lots lists store products as collapsed groups, expands a product’s lots on click, and can change lot selling price and show lot price history. Store Offered Services can change selling price and catalog MRP and show service selling-price history. Store Offered Products and Product Details show product selling-price history. Manage Lots and Product Details use matching lot columns, hide purchase cost behind an info icon and show completed-sales receipts for each lot. Store Offered Products, Manage Lots and Product Details show total, blocked, sold and remaining stock. Add Lot keeps entire lot price and purchase cost in sync with quantity. Acceptance: receive stock, set a valid price and confirm that POS displays the same item, price and available quantity that the backend uses when reserving it. Depends on CAT-002. Lot and aggregate quantities must stay consistent after adjustments. Local Chrome on Kavya verified lot and service price changes and history. POS checkout after those changes was not rerun in this pass. Browser verification of purchase-cost hiding and lot sales receipts is still open after local admin sign-in failed. [Stock and price trace](API_UI_MAPPING.md#cat-003--price-and-stock-a-store-offering) · [Testing](TESTING.md#lot-service-price-and-history) · [Testing](TESTING.md#lot-purchase-cost-and-sales-received)
- **CAT-004 · Create and activate a promotion — partially implemented.** The live screen lists, creates, activates and pauses promotions. The store detail tab remains a mock surface, and update/usage API methods are not exposed on the management page. Acceptance: scoped operators with the intended permissions can configure a promotion for the correct business/store, track its state, and confirm its effect in POS. Depends on ONB-004, applicable catalog scope, and POS-002 for checkout evaluation. [Promotion management trace](API_UI_MAPPING.md#cat-004--create-and-activate-a-promotion)

## ASSESS-601 · Customer registration, address and bookings

Same clean application revisions as the preceding workflow checkpoints. Acceptance checks below are proposed pending owner confirmation.

- **CUS-001 · Register and maintain a scoped customer — partially implemented.** Customer CRUD is wired, but create only defaults the store, so business-only workspace creation can omit the required ownership. Acceptance: authorized users can create and find a customer in the intended business or store, and a rejected mutation shows a reason without changing data. Depends on the assigned workspace and approved scope policy. [Customer trace](API_UI_MAPPING.md#cus-001--register-and-maintain-a-scoped-customer)
- **CUS-002 · Maintain a linked address — backend present, UI integration unverified.** The generic address API and client exist. The traced customer and booking forms edit inline address fields. Acceptance: determine which workflows require a linked address record, preserve ownership when editing it, and verify consistent rendering and scope across clients. [Address trace](API_UI_MAPPING.md#cus-002--maintain-a-linked-address)
- **BKG-001 · Create and manage a service appointment — partially implemented.** The booking screen lists, creates, changes status and deletes. One booking can select more than one service. Form validation, conflict checks, rescheduling and action feedback are incomplete or unverified. Acceptance: choose valid scoped records and a valid slot, persist an appointment once, and show the correct lifecycle and errors. Depends on customer/service and store linkage. [Booking trace](API_UI_MAPPING.md#bkg-001--create-and-manage-a-service-appointment)
- **BKG-002 · Associate a booking with an order — partially implemented.** Completing a walk-in booking now creates a cash service order for every selected service and stores the first order item. Nested POS booking details are still unused, and the nested mapper omits ownership and linkage fields. Acceptance: determine whether linking happens at booking or checkout, persist the same booking under the correct store/order item, and make it visible from both workflows. Depends on BKG-001 and POS-001. [Booking-to-order trace](API_UI_MAPPING.md#bkg-002--associate-a-booking-with-an-order)

## ASSESS-601 · Account and permission administration

Same clean application revisions as the preceding checkpoints. Acceptance checks are proposed pending authorization and session policy.

- **IAM-001 · Maintain scoped user accounts — implemented.** Account listing, deletion, enable and disable have matching frontend and backend routes. User management sends `enabled` when the status changes, and the throwaway disable and enable checks persisted. Acceptance: authorized actions persist the intended enabled state and verify it on reload. Target visibility and authority to change a global account must match approved policy. [User administration trace](API_UI_MAPPING.md#iam-001--maintain-scoped-user-accounts)
- **IAM-002 · Edit shared role permissions — implemented but unverified.** The privileges screen uses the backend role permission routes. Acceptance: authorized changes persist, are visible on reload and are reflected in the affected user's server-resolved context. Scope, revocation timing and multi-tenant effects remain unverified. [Shared privileges trace](API_UI_MAPPING.md#iam-002--edit-shared-role-permissions)
- **IAM-003 · Assign user roles and individual permissions — partially implemented.** `/user-role-permissions` now previews the staff role from the employee directory and does not save role or permission changes. The backend supports a separate role assignment route, and individual allow/deny evaluation is present. An active override-writing endpoint was not identified in the reviewed controllers. Acceptance: use the approved role/override contracts with explicit delegation rules and show success only after persisted access is verified. [User role trace](API_UI_MAPPING.md#iam-003--assign-user-roles-and-individual-permissions)
- **IAM-004 · Change or recover credentials and end sessions — implemented.** Profile password change, public forgot-password, `/reset-password`, first-login password change, and admin, business and store reset triggers are wired. Completing a reset or first-login change signs the user out so they sign in with the new password. [Account lifecycle trace](API_UI_MAPPING.md#iam-004--change-or-recover-credentials-and-end-sessions)

## Coverage reconciliation

The map contains 21 source-mapped capabilities across POS, onboarding, catalog, stock, promotions, customers, bookings and account administration. This is an inventory count. Approved MVP scope has not established a denominator for completion percentages. No capability has verified end-to-end status.

Standalone delivery, virtual-product and payment-info CRUD are administrator surfaces; a dedicated cashier screen is inapplicable to the mapped POS workflow. The component showcase is internal. Active bulk catalog assignment UI and generic linked-address UI remain unknown. Individual override writes remain missing from the active paths reviewed. Self-service reset completion is now on `/reset-password`. Booking scheduling rules remain incomplete in the backend. Runtime verification is blocked for provider and database scenarios until safe environments and test data are confirmed. Reports and legacy offers are outside the active route set, with MVP scope unknown. [Backend assessment](BACKEND_ASSESSMENT.md) · [Frontend assessment](FRONTEND_ASSESSMENT.md)

## Customer membership history

2026-12-29 · Customer membership history verified on isolated V68 with backend 96ffea1 and dashboard bcd1f82. Current and previous subscriptions show benefits and renewals. Shared totals include other members while the timeline keeps their booking references private.

## Completed visit feedback

2026-12-29 · Customer visit feedback verified on isolated V69 with backend 6a6896c and dashboard 1155ee8. Bookings → Rate this visit supports one to five stars and an optional comment up to 1000 characters. Customers can edit their own entries. Seller aggregates are unchanged.

2026-12-29 · Package rebooking and disabled employee fixes verified on an isolated V69 copy at backend d3e3037 and dashboard 2c4e85b. Main backend 9090 restarted and dashboard 5173 responding. No migration required. Repeat packages retain the prior shared window. Fresh packages sum service minutes. Customer booking filters inactive accounts.
