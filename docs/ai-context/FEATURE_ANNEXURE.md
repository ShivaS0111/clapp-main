# Feature annexure

Living status register for completed, partial, pending and deferred work. Update this file whenever a feature is implemented, verified or deferred. Keep [FEATURE_COVERAGE.md](FEATURE_COVERAGE.md), [NEXT_PLAN.md](NEXT_PLAN.md) and [HANDOVER.md](HANDOVER.md) aligned with the same status change.

Status meanings:

- **Completed**: implemented and recorded with source or live evidence.
- **Partial**: some of the workflow exists, or a reusable first slice exists with a remaining vertical gap.
- **Pending**: not implemented for that capability.
- **Deferred**: explicitly parked by the owner.

Last updated: 2026-12-30. Assessed revisions: root `main` `d9c989e`, backend `38de8b1`, dashboard `7ff0040`, design 1 `fb065a2`, design 2 `e9ab167`, website 3 `9cc7906`. Counts below cover 92 product features and 167 vertical capabilities: **118 completed**, **50 partial**, **97 pending**, **1 deferred**. Shared reusable modules add 7 completed capabilities to those status totals.

The local `clapp` database is PostgreSQL at Flyway V3. Configuration seed data is present: business types, categories, brands, roles, permissions and role-permission grants. Kavya Ladies Corner has store Kavya with the live boutique catalog, lots, Hair Care Combo, completed cash POS sales and an Alterations booking. Express Saloons has Hitech City and Banjara Hills with the live salon services. Haircut is bookable on both branches. Remaining Express services still need selling prices. POS checkout still defaults to Cash and can sell on credit to a saved customer when Customer credit is enabled. Customer detail shows the outstanding balance, recent credit entries and repayments. A printable customer credit statement is still absent. Design 1 in `websites/1` on port 5174, design 2 in `websites/2` on port 5176 and website 3 in `websites/3` on port 5177 show how a business benefits from selling, booking and running stores, show Launch as open now, share page links, and create a business account. Clapp admin publishes website 3 theme and regular or detailed content. Studio and Multi-store stay Talk to us. Official Facebook, Instagram and YouTube URLs stay unset until they are added. Account created, invite, password-reset, account activate or deactivate, and staff-access emails are sent. An invite login must set a new password before other access. `/forgot-password` and `/reset-password` complete a password reset. The business list keeps description behind an info icon and shows contact, operating hours and address on the tile. Catalog search matches every typed word across names, descriptions, categories, brands and optional search names. Search names can hold other spellings or languages and stay off the selling name. A store can enable prescription upload. POS and customer checkout can attach an optional prescription ID and file to the order, and order detail shows that prescription for dispensing. A separate pharmacist dispense grant is still absent. Store create requires location, area, city, state and country, and records products, services and packages with the related capabilities. Store offerings store their own selling price at create. Checkout uses a priced lot first, then that stored offering price. Offerings with no lots sell without inventory. Product and service catalogs stay in the System Admin menu. Business and store users open them from the store offering pages. Dashboard and customer shop headers stay fixed while page content scrolls. List screens page collections with a stable always-visible pager. Lists show store, business, customer and currency names, highlight brands, categories, master products and discounts, and link names to the next screen. Login, dashboard, customer shop and Express Saloons share one compact type scale, tile treatment and teal brand color. Signed-in dashboard pages share one content width and shared page headers. POS checkout uses the same header, width and cream product tiles. Business directory and detail show the store type name. The stored session user no longer keeps a password field. Signed-in customer accounts open `/customer/home`, `/customer/products`, `/customer/services` and the other shop sections by URL. Staff `/customers` stays the customer list. Selected delivery and order status tabs keep a readable label. Customer catalog tiles are smaller, and **Add to cart** and **Order for pickup** stay readable. Catalog tiles have a box shadow, and Products, Services, Wishlist and seller catalogs can switch between grid and list. Large screens start in grid, and smaller screens start in list. Category and brand highlights are small clickable colored text. Customer catalog offers include MRP, and product tiles show the store name, brand, discount, seller rating, price and MRP. Category and master-product labels stay off the customer product display. Catalog filters stay aligned under the header while the shop scrolls. On screens 1120px and wider, catalog list view shows two cards per row. Dark theme keeps names, prices, statuses and actions readable on login, the customer shop, Express Saloons and the signed-in dashboard. Dark theme dividers are semi-transparent. The dashboard header and the Craftline sidebar bar share one height and the sidebar color, with a vertical line between the sidebar and the page. Dark dashboard tiles and cards use a translucent fill. Dark theme gray backgrounds use `#31403b52`. Store page Recent Activity, Orders and Sales list the latest order first. `/user-role-permissions` and `/privileges` show readable role names, permission titles and allowed counts. Dark theme tiles use `#1b24219e`. Customer shop and dashboard bodies stay within the header width. Account lifecycle emails and first-login password reset are in the earlier testing notes. The PostgreSQL development cutover checks, website 3 checks and POS customer credit checks are in the latest testing notes. See [NEXT_PLAN.md](NEXT_PLAN.md).

## Update rule

After any feature work:

1. Change the matching row status, evidence and date note in this annexure.
2. Recalculate the completed, partial, pending and deferred counts in the summary.
3. Move the item out of the pending or partial lists when its status changes.
4. Update [NEXT_PLAN.md](NEXT_PLAN.md) if the next slice changed.
5. Record verification in [TESTING.md](TESTING.md) and the current checkpoint in [HANDOVER.md](HANDOVER.md).

## Next pending slices

| Item | Status | Evidence |
| --- | --- | --- |
| Customer-facing | Map or geocoded coverage | Pending | Service coverage distance search uses browser or manual coordinates because there is no geocoder. Home visit addresses are not checked against coverage. |

## Pending capabilities

| Area | Capability | Evidence |
| --- | --- | --- |
| Customer-facing | Standalone seller website | Future work to host one business or store as its own customer website. |
| Reporting | Traffic and conversion analytics | Visitor tracking, conversion rate and most-viewed products need event tracking. A returns workflow and a card, UPI and wallet split are also open. |
| Notifications | Web push for customer messages | Customer messages reach the seller inbox only. |
| Kirana & Supermarket | Loose-goods billing | POS sells whole catalog quantities. |
| Kirana & Supermarket | Fractional quantity support | Order items and lots store integer quantity. |
| Kirana & Supermarket | Unit conversions | No kg, gram, or litre conversion model. |
| Kirana & Supermarket | Barcode scanner integration verification | No barcode field or scanner checkout path. |
| Kirana & Supermarket | Weighing scale integration verification | No scale integration. |
| Kirana & Supermarket | UPI integration verification | Live gateways are Razorpay and Stripe. There is no dedicated UPI settlement path. |
| Boutique, Tailoring & Alterations | Customer measurement profiles | Customer records have contact and address fields only. |
| Boutique, Tailoring & Alterations | Style and fabric details | No style or fabric job fields. |
| Boutique, Tailoring & Alterations | Job assignment | Booking staff assignment is not a tailoring job assignment. |
| Boutique, Tailoring & Alterations | Trial date management | No trial date workflow. |
| Boutique, Tailoring & Alterations | Rework management | No rework job state. |
| Boutique, Tailoring & Alterations | Pickup tracking | Product pickup orders exist. Tailoring pickup tracking does not. |
| Boutique, Tailoring & Alterations | Custom-order billing | POS bills catalog items. No custom-order bill. |
| Boutique, Tailoring & Alterations | Job-specific pricing | Prices are catalog, store, or lot prices. |
| Home Cleaning & Appliance Servicing | Travel time buffers | Conflict checks use booking duration only. |
| Home Cleaning & Appliance Servicing | Service checklists | No checklist on a visit. |
| Home Cleaning & Appliance Servicing | Job photos | No job photo capture. |
| Home Cleaning & Appliance Servicing | Parts consumption tracking | Product stock is not consumed by a service job. |
| Home Cleaning & Appliance Servicing | Customer sign-off | Completion is a staff status change. No customer signature. |
| Gym, Yoga & Coaching Centre | Group class scheduling | Bookings are one customer visit, not a class. |
| Gym, Yoga & Coaching Centre | Recurring classes | No recurrence rule. |
| Gym, Yoga & Coaching Centre | Class capacity management | No class capacity. |
| Gym, Yoga & Coaching Centre | Instructor substitution | No class instructor substitution. |
| Gym, Yoga & Coaching Centre | Attendance management | No class attendance roster. |
| Bakery, Café & Restaurant | Production management | No production batch workflow. |
| Bakery, Café & Restaurant | Ingredient inventory | Developed inventory is sellable product lots. |
| Bakery, Café & Restaurant | Recipe management | No recipes. |
| Bakery, Café & Restaurant | Production yield tracking | No yield records. |
| Bakery, Café & Restaurant | Automatic ingredient deductions | Sales deduct sold products, not recipe ingredients. |
| Bakery, Café & Restaurant | Waste management | Inventory actions include DAMAGE and EXPIRE. No kitchen waste workflow. |
| Bakery, Café & Restaurant | Food order management | POS and pickup orders are retail orders, not food tickets. |
| Bakery, Café & Restaurant | Food modifiers and customizations | No modifiers. |
| Bakery, Café & Restaurant | Kitchen tickets | No kitchen ticket. |
| Bakery, Café & Restaurant | Food preparation statuses | Order statuses are retail fulfillment statuses. |
| Bakery, Café & Restaurant | Table assignments | No tables. |
| Bakery, Café & Restaurant | Split billing | One order has one bill. |
| Gold, Silver & Diamond Jewellery | Gross weight tracking | No weight fields. |
| Gold, Silver & Diamond Jewellery | Net weight tracking | No net weight. |
| Gold, Silver & Diamond Jewellery | Purity management | No purity or karat records. |
| Gold, Silver & Diamond Jewellery | Stone details | No stone records. |
| Gold, Silver & Diamond Jewellery | Certificates management | No certificates. |
| Gold, Silver & Diamond Jewellery | Dated metal-rate management | Prices are catalog and lot selling prices. |
| Gold, Silver & Diamond Jewellery | Making charges | No making-charge component. |
| Gold, Silver & Diamond Jewellery | Old-gold exchange | No exchange intake. |
| Gold, Silver & Diamond Jewellery | Purity assessment | No purity assessment. |
| Gold, Silver & Diamond Jewellery | Exchange deductions | No exchange deductions. |
| Gold, Silver & Diamond Jewellery | Exchange credit | No exchange credit. |
| Gold, Silver & Diamond Jewellery | Custom jewellery orders | No custom jewellery order. |
| Travel Agency & Tour Packages | Travel catalog | Catalog is products, services, and packages. |
| Travel Agency & Tour Packages | Day-by-day itineraries | No itinerary. |
| Travel Agency & Tour Packages | Inclusions and exclusions | Package items list products and services, not tour inclusions. |
| Travel Agency & Tour Packages | Traveller pricing | No adult or child fare model. |
| Travel Agency & Tour Packages | Departure inventory | No departure stock. |
| Travel Agency & Tour Packages | Departure dates | No departure dates. |
| Travel Agency & Tour Packages | Seat capacity | No seat capacity. |
| Travel Agency & Tour Packages | Cross-branch inventory sharing | Stock is store-scoped. |
| Travel Agency & Tour Packages | Passenger details | No passenger records. |
| Travel Agency & Tour Packages | Rooming arrangements | No rooming. |
| Travel Agency & Tour Packages | Supplier confirmations | No supplier confirmation. |
| Travel Agency & Tour Packages | Cancellation rules | Order and booking cancel exist. Tour cancellation rules do not. |
| Car Dealership | VIN-based inventory | No vehicle or VIN records. |
| Car Dealership | Vehicle model and variant management | Catalog products are generic. |
| Car Dealership | Individual vehicle records | No individual vehicle stock. |
| Car Dealership | Exclusive vehicle reservations | Reservations are product quantity. |
| Car Dealership | Allocation management | No allocation queue. |
| Car Dealership | Manufacturer stock updates | No manufacturer feed. |
| Car Dealership | Incoming stock tracking | Lots record received quantity. Incoming vehicle stock is not tracked. |
| Car Dealership | Estimated delivery dates | No vehicle ETA. |
| Car Dealership | Test drive management | No test drive. |
| Car Dealership | Pre-delivery inspection | No PDI. |
| Car Dealership | Vehicle registration | No registration record. |
| Car Dealership | Insurance management | No insurance record. |
| Car Dealership | Vehicle delivery | Product delivery is a cash order, not vehicle handover. |
| Car & Bike Service Centre | Customer vehicle profiles | No vehicle profile. |
| Car & Bike Service Centre | Vehicle service history | Booking history is not vehicle history. |
| Car & Bike Service Centre | Vehicle inspection | No inspection. |
| Car & Bike Service Centre | Workshop bay scheduling | No bay calendar. |
| Car & Bike Service Centre | Technician scheduling | Generic booking assignment is not workshop scheduling. |
| Car & Bike Service Centre | Parts consumption linked to jobs | No job-linked parts issue. |
| Hotel & Lodge | Room-night inventory | No rooms. |
| Hotel & Lodge | Rate plans | No room rates. |
| Hotel & Lodge | Room reservations | No room reservation. |
| Hotel & Lodge | Room allocation | No room allocation. |
| Hotel & Lodge | Reservation amendments | No hotel amendment. |
| Hotel & Lodge | Front desk management | No front desk. |
| Hotel & Lodge | Check-in | Appointment Customer arrived is not hotel check-in. |
| Hotel & Lodge | Checkout | No hotel checkout. |
| Hotel & Lodge | Housekeeping | No housekeeping. |
| Hotel & Lodge | Room status tracking | No room status. |
| Hotel & Lodge | Room turnover management | No turnover workflow. |
| Pharmacy | Eligible staff dispensing permissions | Roles cover POS and catalog. No pharmacist dispense grant. |
| Clinic | Clinical notes | No clinical notes. |
| Clinic | Document management | No clinical document store. |
| Clinic | Patient consent management | No consent records. |

## Partial capabilities

| Area | Capability | Evidence |
| --- | --- | --- |
| Access | Role dashboards | /home uses FallbackDashboard for every role. Dedicated role dashboards are not wired. |
| Organization | Brands | /api/brands exists and product forms multi-select brands. There is no dedicated brands route. |
| Inventory | Serialized or piece inventory | Serialized items exist beside lot stock, with reserve, sell, transfer and history. Piece, VIN and jewellery tagging remain vertical-specific. |
| POS and orders | Razorpay and Stripe checkout | POS can place a pending gateway order and verify Razorpay or Stripe. Only provider verification settles payments, and late webhooks keep settled payments intact. Live captured payment was not run with real keys. |
| POS and orders | Paid pickup refund | POST /api/orders/{id}/pickup-cash-refund exists. Live owner refund stayed disabled without order.refund. |
| POS and orders | Invoice email | POST /api/invoices/{id}/email exists. Invoice screens have no email action. |
| Customers | Loyalty points | Customer records store loyaltyPoints and /api/customers/{id}/loyalty-points can update them. POS wallet tender is not the active checkout path. |
| Customers | Linked address directory | /api/addresses supports CRUD and search. Customer and booking forms use inline address fields. |
| Customer-facing | Express Saloons public catalog | /express-saloons reads a configured tenant catalog without login. Booking and cart stay on the signed-in customer app. |
| Kirana & Supermarket | Customer statements | Customer detail shows recent credit sales, repayments and reversals. There is no printable credit statement. |
| Kirana & Supermarket | Receipt printing verification | POS shows a thermal receipt with Print receipt, and invoices download as PDF. A physical printer was not live-checked. |
| Boutique, Tailoring & Alterations | Tailoring job management | Generic job cards cover intake, estimate, approval, status history and handover. There is no tailoring-specific job record. |
| Boutique, Tailoring & Alterations | Advance deposits | Generic cash quotes keep a deposit and remaining balance. There is no tailoring-job deposit schedule. |
| Boutique, Tailoring & Alterations | Outstanding balance tracking | Generic cash quotes keep paid amount and remaining balance. There is no tailoring-job balance ledger. |
| Fashion & Imitation Jewellery | Piece-level inventory tracking | Serialized items exist beside lot stock. Fashion piece-level inventory is not a dedicated workflow. |
| Fashion & Imitation Jewellery | Unique item tagging | Serial numbers identify unique items. Fashion piece tags are not a dedicated workflow. |
| Fashion & Imitation Jewellery | Branch transfer history | Serialized items can transfer between same-business stores, and history stays readable after the move. Fashion piece transfer is not a dedicated workflow. |
| Fashion & Imitation Jewellery | Repair management | Generic job cards cover intake through handover. There is no jewellery repair workflow. |
| Fashion & Imitation Jewellery | Resizing job management | Generic job cards cover intake through handover. There is no resizing-specific job. |
| Home Cleaning & Appliance Servicing | Service area management | Services define city, area or pincode, and distance coverage for customer discovery. There is no map, and home visit addresses are not checked against coverage. |
| Home Cleaning & Appliance Servicing | Technician dispatch | Home bookings advance Assign staff, Dispatch staff, and Staff arrived. There is no routing or travel plan. |
| Home Cleaning & Appliance Servicing | Field service job cards | Generic job cards cover intake, estimate, approval, status history and handover. Field checklists, photos and sign-off remain absent. |
| Gym, Yoga & Coaching Centre | Waitlists | Booking waitlist rows move from WAITING to OFFERED. There is no class waitlist. |
| Gym, Yoga & Coaching Centre | Customer check-in | Appointment check-in exists as Customer arrived. Class check-in does not. |
| Gold, Silver & Diamond Jewellery | Tagged jewellery inventory | Serialized items sit beside lot stock. Gold tagging, weight and purity fields are absent. |
| Gold, Silver & Diamond Jewellery | Piece-level reservations | Serialized items can be reserved. Jewellery piece reservation is not a dedicated workflow. |
| Gold, Silver & Diamond Jewellery | Piece-level branch transfers | Serialized items can transfer between same-business stores. Jewellery piece transfer is not a dedicated workflow. |
| Gold, Silver & Diamond Jewellery | Itemized quotations | Generic cash quotes keep versions, expiry, deposit and balance. Jewellery quotes do not snapshot metal rates. |
| Gold, Silver & Diamond Jewellery | Invoice price snapshots | Invoices snapshot order line prices and GST. They do not snapshot metal rates. |
| Gold, Silver & Diamond Jewellery | Jewellery repair intake | Generic job cards cover intake. There is no jewellery-specific repair intake. |
| Gold, Silver & Diamond Jewellery | Repair status tracking | Job cards keep status history from INTAKE through HANDED_OVER. Jewellery repair status is not a dedicated workflow. |
| Gold, Silver & Diamond Jewellery | Handover history | Job-card events record handover. There is no jewellery handover log. |
| Travel Agency & Tour Packages | Temporary seat holds | Booking slot holds last 15 minutes. There is no tour seat hold. |
| Travel Agency & Tour Packages | Waitlists | Booking waitlist rows move from WAITING to OFFERED. There is no tour waitlist. |
| Travel Agency & Tour Packages | Travel quotations | Generic cash quotes keep versions, expiry, deposit and balance. There is no travel quotation document. |
| Travel Agency & Tour Packages | Deposits | Generic cash quotes accept a cash deposit. There is no travel deposit schedule. |
| Travel Agency & Tour Packages | Balance payment deadlines | Generic cash quotes keep remaining balance and expiry. There is no traveller balance deadline. |
| Car Dealership | Branch transfers | Serialized items can transfer between same-business stores. There is no vehicle transfer workflow. |
| Car Dealership | Customer waiting lists | Booking waitlist rows exist. There is no vehicle waiting list. |
| Car Dealership | On-road quotations | Generic cash quotes exist. There is no on-road vehicle quotation. |
| Car Dealership | Customer handover tracking | Generic job cards can record handover. There is no vehicle handover record. |
| Car & Bike Service Centre | Workshop job cards | Generic job cards cover intake, estimate, approval, status history and handover. There is no workshop-specific job card. |
| Car & Bike Service Centre | Service estimates | Generic cash quotes and job-card estimates exist. There is no workshop estimate document. |
| Car & Bike Service Centre | Customer approvals | Customers can approve a quote or job estimate. There is no workshop estimate approval. |
| Pharmacy | Prescription management | Stores can enable prescription upload. Orders store an optional prescription ID and file. Products are not marked prescription-only. |
| Pharmacy | Medicine dispensing workflow | Order detail shows the attached prescription for staff while fulfilling. There is no separate dispense status. |
| Pharmacy | Prescription-linked dispensing records | The order keeps the prescription ID and uploaded file. |
| Pharmacy | Medicine-specific inventory | Lot inventory, stock, and expiry exist. Medicine attributes such as strength or schedule are absent. |
| Clinic | Patient records | Customer records exist. They are not clinical patient charts. |
| Clinic | Patient data access controls | Tenant and role scope apply to customers. There is no clinical access model. |

## Deferred capabilities

| Area | Capability | Evidence |
| --- | --- | --- |
| Notifications | Native seller push | User deferred native seller push before implementation. Seller web push remains available. |

## Product features

| Area | Feature | Status | Evidence |
| --- | --- | --- | --- |
| Access | Sign-in, refresh, logout, and session revocation | Completed | AuthController login, refresh, logout, change-password. Dashboard signs out inactive or revoked sessions. |
| Access | Password recovery APIs | Completed | forgot-password and reset-password exist. Login, `/forgot-password` and `/reset-password` complete a reset. Admin, business and store reset actions send the reset email. |
| Access | Account lifecycle emails | Completed | Account created, invite with a temporary password, password reset, account activate or deactivate, and staff-access emails are sent. An invite login must set a new password before other access. |
| Access | User accounts | Completed | /user-management and /api/users list, create, update, enable, disable, and delete accounts. |
| Access | Roles, privileges, and permission preview | Completed | /privileges edits role grants with readable permission rows. /user-role-permissions previews a person’s assigned role and allowed actions. |
| Access | Business memberships | Completed | /api/memberships covers assignment, activate, deactivate, and history. |
| Access | Employee management | Completed | /employee-management assigns roles and stores, and records activate, deactivate, invite, password reset, and history. The store Personnel tab manages employees in place. |
| Access | Workspace context and route guards | Completed | GET /api/me/context, sidebar permission checks, and business/store switching. The sidebar and top header stay fixed while page content scrolls. List screens page collections with a stable pager. Lists show workspace names, highlight chips, extra filters and name links. |
| Access | Store staff navigation and single-store scope | Completed | Store staff see management pages only with a management permission, and single-store staff have their business and store applied automatically. Product and service catalogs are reached from the store offering pages. |
| Access | Role dashboards | Partial | /home uses FallbackDashboard for every role. Dedicated role dashboards are not wired. |
| Access | Audit events | Completed | /audit-events lists durable login, denial, and mutation rows for user.read and filters by date range. |
| Access | Profile | Completed | /profile covers signed-in account details and password change. |
| Organization | Business types | Completed | /business-types and /api/business-type maintain type records. |
| Organization | Categories | Completed | /categories supports hierarchy, search, and child categories. |
| Organization | Brands | Partial | /api/brands exists and product forms multi-select brands. There is no dedicated brands route. |
| Organization | Businesses | Completed | /businesses, /business/:id, and /api/business cover create, update, status, and search. The list shows contact, hours and address, and an info icon reveals the description. |
| Organization | Stores, country, and currency | Completed | /stores and /store/:id cover store create, edit, metrics, and country-based currency. Create requires store location, area, city, state and country. Latitude and longitude are optional. Create also records products, services and packages, turns on the required related capabilities, and leaves optional capabilities for later. |
| Organization | Business capabilities | Completed | /capabilities toggles POS, bookings, home visits, lots, packages, pickup, delivery, subscriptions, customer credit, prescription upload, and max booking minutes. |
| Organization | Live store page tabs | Completed | Products, Services, Inventory, Personnel, Customers, Appointments, Orders, Promotions and Alerts use live data. Expenses and Suppliers are hidden. |
| Organization | GST configuration | Completed | /gst-settings and /api/gst cover platform TCS, seller GSTIN, and store state. Forms show validation messages and HSN/SAC is read from the selling store. |
| Organization | File upload | Completed | /api/files upload and delete serve catalog and offering images. |
| Catalog | Product catalog | Completed | /manage-products maintains business products with categories, brands, MRP, GST, and images. System Admin keeps it in the menu. Other roles open it from Store Offered Products. |
| Catalog | Service catalog | Completed | /manage-services stores duration, visit location STORE/HOME/BOTH/ONLINE, min cost, MRP, and selling price. System Admin keeps it in the menu. Other roles open it from Store Offered Services. |
| Catalog | Store offered products | Completed | /store-offered-products assigns offerings, copies the catalog amount onto the offering unless the store changes it, shows stock and lot counts, opens product details, orders, and reviews, and links to the product catalog. Lists show store names, currency names, brand, category and master-product highlights. |
| Catalog | Store offered services | Completed | /store-offered-services stores the create-time selling price on the offering, sets MRP, visit location, and selling-price history, and links to the service catalog. |
| Catalog | Packages | Completed | /packages builds product and service bundles with quantity, expiry, suggested price, and catalog flags. |
| Catalog | Promotions | Completed | /promotions lists, creates, activates, pauses, and previews store or business promotions. |
| Catalog | Price history | Completed | Lot, product, and service selling-price history is available from lots, offerings, and product details. |
| Catalog | Catalog search | Completed | Product, service, package and subscription forms save optional search names. Customer, staff, POS and package search match every typed word, including another script. Customer search suggests matching names after two characters. |
| Inventory | Lot management | Completed | /manage-lots creates, edits, and deletes lots, groups them by product with summaries, sorting and filters, and shows cost, sales and stock value. |
| Inventory | Stock counts | Completed | Lots and store inventory show total, blocked, sold, and remaining. Low-stock read exists on /api/store-inventory/{storeId}/low-stock. |
| Inventory | FEFO reservation and sale | Completed | Checkout allocates available lots by earliest expiry, blocks quantity, then converts blocked stock to sold. An offering with no lots sells at the stored store price and skips reservation. |
| Inventory | Lot sales and transactions | Completed | GET /api/product-lots/{lotId}/sales and transactions feed receipts for all settled sales and lot history. Package revenue is split by component value. |
| Inventory | Serialized or piece inventory | Partial | Serialized items exist beside lot stock, with reserve, sell, transfer and history. Piece, VIN and jewellery tagging remain vertical-specific. |
| POS and orders | Point of sale | Completed | /pos sells store products, services, and packages, restores unfinished carts, and uses server price preview. Products with no lots stay sellable at the stored offering price. Checkout uses the shared page header, content width and readable cream product tiles. |
| POS and orders | GST, coupons, and manual discounts | Completed | POS preview shows GST. Coupon and order.discount line or bill discounts apply before tender. |
| POS and orders | Cash checkout and thermal receipt | Completed | Cash receipt records tender, completion writes the sale, and PaidOrderReceipt offers Print receipt. |
| POS and orders | Customer credit checkout | Completed | POS keeps Cash as the default. Credit requires a saved customer and the CREDIT capability. Recording credit marks the order paid, adds the sale to the customer ledger, and lets the order complete and invoice. |
| POS and orders | Razorpay and Stripe checkout | Partial | POS can place a pending gateway order and verify Razorpay or Stripe. Only provider verification settles payments, and late webhooks keep settled payments intact. Live captured payment was not run with real keys. |
| POS and orders | Orders list and details | Completed | /orders filters by date and status, latest first. /orders/:id shows lines, payment, invoice, pickup, and delivery. The store Orders tab uses expandable order cards and lists the latest order first. Store Recent Activity and the store Sales list also show the latest order first. The list and breakdown show the store name and customer name with links. |
| POS and orders | Customer pickup orders | Completed | Customer pickup reserves stock as READY_FOR_PICKUP. Staff collect cash and complete PICKUP_COMPLETED. Unpaid pickup can be cancelled. |
| POS and orders | Customer home delivery | Completed | CustomerShop and SellerCart place cash-on-delivery orders. Staff move them through the delivery steps to DELIVERED. Unlinked DELIVERY stores can sell. |
| POS and orders | Paid pickup refund | Partial | POST /api/orders/{id}/pickup-cash-refund exists. Live owner refund stayed disabled without order.refund. |
| POS and orders | Staff home delivery workflow | Completed | POS and /deliveries create and advance deliveries from accepted through packed, assigned and out for delivery to DELIVERED. Selected delivery and order status tabs keep a readable label. |
| POS and orders | Delivery fees, areas and paid refunds | Completed | Stores set a cash delivery fee and optional areas on `/deliveries`. Checkout adds the fee. Paid cash deliveries can be refunded before they go out. |
| POS and orders | Invoices | Completed | /invoices generates, lists, voids, and downloads PDF invoices after settled completed sales. |
| POS and orders | Invoice email | Partial | POST /api/invoices/{id}/email exists. Invoice screens have no email action. |
| Bookings | Staff appointment booking | Completed | /bookings New Booking searches or creates a customer, selects services, staff, date, time, and duration. Package visits can assign a professional per service. |
| Bookings | Multiple services on one booking | Completed | New Booking uses service checkboxes. Completion invoices every selected walk-in service or reserves one visit per subscribed service. Package staff are stored per service (V68). |
| Bookings | Store, home, and online visits | Completed | Services store visit location. Staff and customers can book STORE, HOME, or ONLINE. HOME needs address and phone. ONLINE needs no address. |
| Bookings | Home visits board | Completed | /home-visits lists HOME bookings and advances Assign staff, Dispatch staff, and Staff arrived. |
| Bookings | Live slots and conflict checks | Completed | Customer slot search uses store hours, hides occupied and held times, and rejects assigned-employee overlap, leave, off-shift and ineligible staff. |
| Bookings | Staff lifecycle | Completed | In-store: Accept, Confirm, Customer arrived, Start, Complete, Close. Online uses SESSION_* statuses. No-show and cancel are available. |
| Bookings | Walk-in cash at booking or completion | Completed | Staff can Pay now or Pay after completion. Completion attaches an invoice. Staff cancellation of a prepaid booking refunds the cash. |
| Bookings | Customer self-service booking | Completed | Customer shop and subscription booking place visits, cancel, reschedule and book again from a completed visit. Meeting link appears after confirmation. Customers can rate a completed visit. |
| Bookings | Customer employee choice | Completed | When customerMayChooseEmployee is on, customers choose an available employee on catalog and subscription bookings. Rescheduling keeps that employee when they are free. |
| Subscriptions | Subscription packages and sale | Completed | /subscriptions creates Monthly, Unlimited, Family, and Flexible packages and sells them for cash. |
| Subscriptions | Seats, login, renewal, and quota | Completed | Sold seats share a visit ledger. Staff can add a seat, create a customer login, renew, and book against remaining visits. |
| Subscriptions | Customer subscription visits | Completed | Customer Subscriptions books prepaid STORE, HOME, or ONLINE visits and shows remaining visits, previous terms and visit history. |
| Customers | Customer records | Completed | /customers creates, searches, and edits store or business customers, with completed-order counts and spend. The list shows the store name and filters by status. A remaining credit balance is shown on the list. |
| Customers | Customer relationship profile | Completed | /customers/:customerId shows analytics, orders with payment details, bookings, subscriptions, coupons, ratings and chat across managed businesses and stores. Credit outstanding, recent ledger rows and repayments are on the same page. |
| Customers | Personal coupon and promotion assignment | Completed | Staff with coupon.assign assign a personal copy of an existing offer for one store. coupon.create issues custom coupons. |
| Customers | Customer chat and unread alerts | Completed | One thread per customer and store, with unread counts, Seen status and seller inbox alerts. |
| Customers | Purchase and delivery ratings | Completed | Customers rate products, services, packages and deliveries from completed orders. |
| Customers | Loyalty points | Partial | Customer records store loyaltyPoints and /api/customers/{id}/loyalty-points can update them. POS wallet tender is not the active checkout path. |
| Customers | Linked address directory | Partial | /api/addresses supports CRUD and search. Customer and booking forms use inline address fields. |
| Customer-facing | Signed-in customer marketplace | Completed | CUSTOMER or GUEST accounts open CustomerAppPage on `/customer/home`, `/customer/products`, `/customer/services`, `/customer/sellers`, `/customer/purchases`, `/customer/bookings`, `/customer/updates`, `/customer/wishlist`, `/customer/cart` and `/customer/subscriptions`. Staff `/customers` stays the customer list. |
| Customer-facing | Customer catalog discovery | Completed | Catalog search matches every typed word and optional search names, and the shop suggests matching names after two characters. Linked stores expose pickup products and services on compact catalog tiles with a box shadow. Other active DELIVERY stores expose delivery products. Services from other stores appear when their coverage matches the customer's location. The seller filter supports search and multiple selection. Products, Services, Wishlist and seller catalogs switch between grid and list. Large screens start in grid, and screens at 940px or narrower start in list. Customer offers include MRP. Tiles show the store name, brand, discount when MRP is above the selling price, seller rating, price and MRP. Category and master-product labels stay off the customer product display, and category filters remain in the sidebar. Brand highlights are small clickable colored text and filter the catalog. Catalog filters stay aligned under the header while the shop scrolls. On screens 1120px and wider, list view shows two cards per row. Narrower screens keep one list column. An expanded pickup or booking form spans the list width. Tile actions stay **Add to cart** and **Order for pickup**. |
| Customer-facing | Service coverage and location search | Completed | Catalog and store services set city, area or distance coverage (V65). The Services tab collects customer location preferences, and booking a matching service links the customer to that store. |
| Customer-facing | Cart, wishlist, and seller ratings | Completed | Cart is per user in session storage. Adding a product, changing quantity, removing a line and reloading keep the cart. Wishlist and seller star ratings persist through /api/customer-app. |
| Customer-facing | Customer pickup and delivery checkout | Completed | Single-item and cart checkout place pickup or cash-on-delivery orders, carts accept coupon codes, and purchase history is shown. |
| Customer-facing | Seller activity page | Completed | My activity shows the customer's orders, bookings, subscriptions, coupons, ratings and chat for one linked seller. |
| Customer-facing | Standalone seller website | Pending | Future work to host one business or store as its own customer website. |
| Customer-facing | Public Clapp website | Completed | Design 1 in `websites/1` on port 5174, design 2 in `websites/2` on port 5176 and website 3 in `websites/3` on port 5177 show the business benefits of selling, booking, stock, staff and customer visits, show Launch as open now, share page links, and create a business account through `POST /api/public/business-signup`. Website 3 also offers Harbor, Linen, Ink and Grove themes plus regular or detailed content. Clapp admin publishes those choices on `/public-site`. Official Facebook, Instagram and YouTube URLs stay unset until they are added. |
| Customer-facing | Express Saloons public catalog | Partial | /express-saloons reads a configured tenant catalog without login. Booking and cart stay on the signed-in customer app. |
| Notifications | Seller inbox | Completed | The dashboard bell reads /api/me/seller-notifications, keeps unread and cleared state, and opens the related order, booking or customer chat. |
| Notifications | Seller web push | Completed | Chrome can register /api/me/seller-push and receive order and booking alerts while the dashboard is backgrounded or closed. |
| Notifications | Web push for customer messages | Pending | Customer messages reach the seller inbox only. |
| Notifications | Customer confirmations and reminders | Completed | Customer Updates lists booking notices. A reminder job wrote Appointment reminder for tomorrow's confirmed booking. |
| Reporting | Store sales, invoices, and metrics | Completed | Store details, POS metrics, invoices, and /api/stores/{storeId}/metrics show store-scoped sales by currency. |
| Reporting | Shared date filter and readable statuses | Completed | Dated lists share DateFilter, and statusLabel shows readable status names. |
| Reporting | Dedicated reports route | Completed | /reports, the dashboard and the Business and Store Analytics tabs share AnalyticsView over /api/analytics, with CSV and PDF export. |
| Reporting | Store offering filters and insights | Completed | /store-offered-products and /store-offered-services filter by catalog category, brand and business type and show stat cards, today's orders and bookings, and top sellers and bookings. |
| Reporting | Traffic and conversion analytics | Pending | Visitor tracking, conversion rate and most-viewed products need event tracking. A returns workflow and a card, UPI and wallet split are also open. |
| Bookings | Staff shifts, leave and service eligibility | Completed | /scheduling saves weekday shifts, dated leave and service mapping. Until a store saves any shift, employees stay available during store hours. |
| Bookings | Slot holds and waitlist | Completed | Holds last 15 minutes. Waitlist rows move from WAITING to OFFERED. /scheduling lists both. |
| POS and orders | Cash quotes | Completed | /quotes keeps versions, expiry, deposit, paid amount and balance. Customers can approve a sent quote. |
| Inventory | Serialized item register and transfer | Completed | /serials registers, reserves, sells and transfers serials beside lot stock. History remains readable after a move. |
| Bookings | Job cards | Completed | /job-cards covers INTAKE through HANDED_OVER, including estimate, customer approval and status history. |
| Customer-facing | Customer Updates inbox | Completed | The customer Updates tab lists booking, quote, job and waitlist notices, including the next-day appointment reminder. |
| Reporting | Branch report | Completed | The Branches tab of /reports compares stores for the chosen period and lists all-time open jobs and live quotes. |
| Notifications | Native seller push | Deferred | User deferred native seller push before implementation. Seller web push remains available. |

## Salon, Spa & Barber

| Capability | Status | Evidence |
| --- | --- | --- |
| Professional shift scheduling | Completed | Staff save weekday shifts on /scheduling. Local Chrome listed Tuesday shifts for two NVC employees. |
| Staff leave management | Completed | Staff save dated leave on /scheduling. Leave blocked that employee's customer slots. |
| Service duration management | Completed | Catalog and store services store duration. Bookings use duration and a max-minutes cap. |
| Staff service eligibility | Completed | Eligibility maps employees to store services. Mapping only the owner to Meat Cutting Service hid the cashier afternoon slots. |
| Online customer booking | Completed | Customer shop and subscription booking place STORE, HOME, and ONLINE visits. |
| Live slot availability | Completed | Customer slots follow store hours, with a 09:00-18:00 fallback, and hide occupied, held, leave, off-shift and ineligible times. |
| Professional selection | Completed | Staff can assign or reassign a professional per package service with shared-window conflict prevention (V68, see TESTING.md). Customers can choose an available professional on catalog and subscription bookings when the store setting is on. |
| Booking confirmations | Completed | Staff Accept and Confirm a booking. Seller inbox alerts fire on booking writes. Customer Updates lists booking notices and the next-day reminder. |
| Rescheduling and cancellation | Completed | Customers can cancel or reschedule before the store cancel-hours cutoff. Staff can cancel and change status. |
| Customer check-in | Completed | In-store bookings advance from confirmed to Customer arrived, then Start service. |
| No-show management | Completed | Staff can mark CUSTOMER_NO_SHOW. A subscription no-show consumes the visit. |
| Professional-specific service pricing | Completed | PROFESSIONAL_PRICING controls professional rate editing and new booking quotes. Chrome verified INR 375 enabled and INR 200 disabled for the same service and professional, including invoices. |
| Service add-ons | Completed | Paid service pairs, optional extras and itemized invoices verified on V67. See TESTING.md. |
| Paid add-on appointment duration | Completed | `ADD_ON_EXTENDS_DURATION` lets each store extend the visit by add-on durations or keep the parent duration while staff can lengthen it. Default keeps the parent duration. |
| Customer self-service portal | Completed | Signed-in customers have catalog, cart, purchases, bookings, wishlist, and subscriptions. |
| Rebooking | Completed | Chrome verified new paid and subscription visits with current staff and slots. See TESTING.md. |
| Membership history | Completed | 2026-12-29 · Customer membership history verified on isolated V68 with backend 96ffea1 and dashboard bcd1f82. Profile → Subscriptions shows previous terms, renewals and visit usage. |
| Customer feedback | Completed | Customers rate and comment on a completed visit from Bookings. Verified on V69 at backend 6a6896c and dashboard 1155ee8, then on the local V69 database. |
| Simultaneous booking conflict prevention | Completed | Assigned employee overlap is rejected. Customer slot search hides conflicting times. |
| Branch-specific pricing verification | Completed | Each store offering has its own price. Earlier Express branch price checks used store prices. |

## Kirana & Supermarket

| Capability | Status | Evidence |
| --- | --- | --- |
| Loose-goods billing | Pending | POS sells whole catalog quantities. |
| Fractional quantity support | Pending | Order items and lots store integer quantity. |
| Unit conversions | Pending | No kg, gram, or litre conversion model. |
| Khata / customer credit management | Completed | POS can sell on credit to a saved customer, record the sale on the customer ledger, and complete the order. Guest checkout cannot use credit. |
| Partial credit repayments | Completed | Customer detail records a repayment that cannot exceed the outstanding balance. Live Kavya repayments of ₹10.00, ₹15.00 and ₹25.00 cleared the throwaway customer. |
| Customer statements | Partial | Customer detail shows recent credit sales, repayments and reversals. There is no printable credit statement. |
| Outstanding balance tracking | Completed | Each credit sale and repayment updates customers.credit_balance. The customer list shows a remaining balance, and customer detail shows Outstanding. |
| Barcode scanner integration verification | Pending | No barcode field or scanner checkout path. |
| Weighing scale integration verification | Pending | No scale integration. |
| Receipt printing verification | Partial | POS shows a thermal receipt with Print receipt, and invoices download as PDF. A physical printer was not live-checked. |
| UPI integration verification | Pending | Live gateways are Razorpay and Stripe. There is no dedicated UPI settlement path. |
| Expiry-aware stock selection | Completed | Lots store expiry. Checkout allocates available lots in FEFO order. |
| Online pickup orders | Completed | Customer pickup checkout reserves stock and staff complete pickup. |
| Local delivery orders | Completed | Cash-on-delivery placement and the staff delivery workflow through DELIVERED are implemented. |

## Boutique, Tailoring & Alterations

| Capability | Status | Evidence |
| --- | --- | --- |
| Customer measurement profiles | Pending | Customer records have contact and address fields only. |
| Style and fabric details | Pending | No style or fabric job fields. |
| Tailoring job management | Partial | Generic job cards cover intake, estimate, approval, status history and handover. There is no tailoring-specific job record. |
| Job assignment | Pending | Booking staff assignment is not a tailoring job assignment. |
| Trial date management | Pending | No trial date workflow. |
| Rework management | Pending | No rework job state. |
| Pickup tracking | Pending | Product pickup orders exist. Tailoring pickup tracking does not. |
| Custom-order billing | Pending | POS bills catalog items. No custom-order bill. |
| Job-specific pricing | Pending | Prices are catalog, store, or lot prices. |
| Advance deposits | Partial | Generic cash quotes keep a deposit and remaining balance. There is no tailoring-job deposit schedule. |
| Outstanding balance tracking | Partial | Generic cash quotes keep paid amount and remaining balance. There is no tailoring-job balance ledger. |

## Fashion & Imitation Jewellery

| Capability | Status | Evidence |
| --- | --- | --- |
| Piece-level inventory tracking | Partial | Serialized items exist beside lot stock. Fashion piece-level inventory is not a dedicated workflow. |
| Unique item tagging | Partial | Serial numbers identify unique items. Fashion piece tags are not a dedicated workflow. |
| Branch transfer history | Partial | Serialized items can transfer between same-business stores, and history stays readable after the move. Fashion piece transfer is not a dedicated workflow. |
| Repair management | Partial | Generic job cards cover intake through handover. There is no jewellery repair workflow. |
| Resizing job management | Partial | Generic job cards cover intake through handover. There is no resizing-specific job. |

## Home Cleaning & Appliance Servicing

| Capability | Status | Evidence |
| --- | --- | --- |
| Service area management | Partial | Services define city, area or pincode, and distance coverage for customer discovery. There is no map, and home visit addresses are not checked against coverage. |
| Technician dispatch | Partial | Home bookings advance Assign staff, Dispatch staff, and Staff arrived. There is no routing or travel plan. |
| Travel time buffers | Pending | Conflict checks use booking duration only. |
| Technician assignment | Completed | Staff New Booking and home visits assign a store employee, and overlap is blocked. |
| Field service job cards | Partial | Generic job cards cover intake, estimate, approval, status history and handover. Field checklists, photos and sign-off remain absent. |
| Service checklists | Pending | No checklist on a visit. |
| Job photos | Pending | No job photo capture. |
| Parts consumption tracking | Pending | Product stock is not consumed by a service job. |
| Customer sign-off | Pending | Completion is a staff status change. No customer signature. |

## Gym, Yoga & Coaching Centre

| Capability | Status | Evidence |
| --- | --- | --- |
| Group class scheduling | Pending | Bookings are one customer visit, not a class. |
| Recurring classes | Pending | No recurrence rule. |
| Class capacity management | Pending | No class capacity. |
| Waitlists | Partial | Booking waitlist rows move from WAITING to OFFERED. There is no class waitlist. |
| Instructor substitution | Pending | No class instructor substitution. |
| Attendance management | Pending | No class attendance roster. |
| Customer check-in | Partial | Appointment check-in exists as Customer arrived. Class check-in does not. |
| Visit history | Completed | Customer bookings, purchases, and subscription visits are listed in the customer app. |

## Bakery, Café & Restaurant

| Capability | Status | Evidence |
| --- | --- | --- |
| Production management | Pending | No production batch workflow. |
| Ingredient inventory | Pending | Developed inventory is sellable product lots. |
| Recipe management | Pending | No recipes. |
| Production yield tracking | Pending | No yield records. |
| Automatic ingredient deductions | Pending | Sales deduct sold products, not recipe ingredients. |
| Waste management | Pending | Inventory actions include DAMAGE and EXPIRE. No kitchen waste workflow. |
| Food order management | Pending | POS and pickup orders are retail orders, not food tickets. |
| Food modifiers and customizations | Pending | No modifiers. |
| Kitchen tickets | Pending | No kitchen ticket. |
| Food preparation statuses | Pending | Order statuses are retail fulfillment statuses. |
| Table assignments | Pending | No tables. |
| Split billing | Pending | One order has one bill. |

## Gold, Silver & Diamond Jewellery

| Capability | Status | Evidence |
| --- | --- | --- |
| Tagged jewellery inventory | Partial | Serialized items sit beside lot stock. Gold tagging, weight and purity fields are absent. |
| Gross weight tracking | Pending | No weight fields. |
| Net weight tracking | Pending | No net weight. |
| Purity management | Pending | No purity or karat records. |
| Stone details | Pending | No stone records. |
| Certificates management | Pending | No certificates. |
| Piece-level reservations | Partial | Serialized items can be reserved. Jewellery piece reservation is not a dedicated workflow. |
| Piece-level branch transfers | Partial | Serialized items can transfer between same-business stores. Jewellery piece transfer is not a dedicated workflow. |
| Dated metal-rate management | Pending | Prices are catalog and lot selling prices. |
| Making charges | Pending | No making-charge component. |
| Itemized quotations | Partial | Generic cash quotes keep versions, expiry, deposit and balance. Jewellery quotes do not snapshot metal rates. |
| Invoice price snapshots | Partial | Invoices snapshot order line prices and GST. They do not snapshot metal rates. |
| Old-gold exchange | Pending | No exchange intake. |
| Purity assessment | Pending | No purity assessment. |
| Exchange deductions | Pending | No exchange deductions. |
| Exchange credit | Pending | No exchange credit. |
| Custom jewellery orders | Pending | No custom jewellery order. |
| Jewellery repair intake | Partial | Generic job cards cover intake. There is no jewellery-specific repair intake. |
| Repair status tracking | Partial | Job cards keep status history from INTAKE through HANDED_OVER. Jewellery repair status is not a dedicated workflow. |
| Handover history | Partial | Job-card events record handover. There is no jewellery handover log. |

## Travel Agency & Tour Packages

| Capability | Status | Evidence |
| --- | --- | --- |
| Travel catalog | Pending | Catalog is products, services, and packages. |
| Day-by-day itineraries | Pending | No itinerary. |
| Inclusions and exclusions | Pending | Package items list products and services, not tour inclusions. |
| Traveller pricing | Pending | No adult or child fare model. |
| Departure inventory | Pending | No departure stock. |
| Departure dates | Pending | No departure dates. |
| Seat capacity | Pending | No seat capacity. |
| Temporary seat holds | Partial | Booking slot holds last 15 minutes. There is no tour seat hold. |
| Waitlists | Partial | Booking waitlist rows move from WAITING to OFFERED. There is no tour waitlist. |
| Cross-branch inventory sharing | Pending | Stock is store-scoped. |
| Passenger details | Pending | No passenger records. |
| Rooming arrangements | Pending | No rooming. |
| Supplier confirmations | Pending | No supplier confirmation. |
| Travel quotations | Partial | Generic cash quotes keep versions, expiry, deposit and balance. There is no travel quotation document. |
| Deposits | Partial | Generic cash quotes accept a cash deposit. There is no travel deposit schedule. |
| Balance payment deadlines | Partial | Generic cash quotes keep remaining balance and expiry. There is no traveller balance deadline. |
| Cancellation rules | Pending | Order and booking cancel exist. Tour cancellation rules do not. |

## Car Dealership

| Capability | Status | Evidence |
| --- | --- | --- |
| VIN-based inventory | Pending | No vehicle or VIN records. |
| Vehicle model and variant management | Pending | Catalog products are generic. |
| Individual vehicle records | Pending | No individual vehicle stock. |
| Exclusive vehicle reservations | Pending | Reservations are product quantity. |
| Branch transfers | Partial | Serialized items can transfer between same-business stores. There is no vehicle transfer workflow. |
| Allocation management | Pending | No allocation queue. |
| Customer waiting lists | Partial | Booking waitlist rows exist. There is no vehicle waiting list. |
| Manufacturer stock updates | Pending | No manufacturer feed. |
| Incoming stock tracking | Pending | Lots record received quantity. Incoming vehicle stock is not tracked. |
| Estimated delivery dates | Pending | No vehicle ETA. |
| Test drive management | Pending | No test drive. |
| On-road quotations | Partial | Generic cash quotes exist. There is no on-road vehicle quotation. |
| Pre-delivery inspection | Pending | No PDI. |
| Vehicle registration | Pending | No registration record. |
| Insurance management | Pending | No insurance record. |
| Vehicle delivery | Pending | Product delivery is a cash order, not vehicle handover. |
| Customer handover tracking | Partial | Generic job cards can record handover. There is no vehicle handover record. |

## Car & Bike Service Centre

| Capability | Status | Evidence |
| --- | --- | --- |
| Customer vehicle profiles | Pending | No vehicle profile. |
| Vehicle service history | Pending | Booking history is not vehicle history. |
| Workshop job cards | Partial | Generic job cards cover intake, estimate, approval, status history and handover. There is no workshop-specific job card. |
| Vehicle inspection | Pending | No inspection. |
| Service estimates | Partial | Generic cash quotes and job-card estimates exist. There is no workshop estimate document. |
| Customer approvals | Partial | Customers can approve a quote or job estimate. There is no workshop estimate approval. |
| Workshop bay scheduling | Pending | No bay calendar. |
| Technician scheduling | Pending | Generic booking assignment is not workshop scheduling. |
| Parts consumption linked to jobs | Pending | No job-linked parts issue. |

## Hotel & Lodge

| Capability | Status | Evidence |
| --- | --- | --- |
| Room-night inventory | Pending | No rooms. |
| Rate plans | Pending | No room rates. |
| Room reservations | Pending | No room reservation. |
| Room allocation | Pending | No room allocation. |
| Reservation amendments | Pending | No hotel amendment. |
| Front desk management | Pending | No front desk. |
| Check-in | Pending | Appointment Customer arrived is not hotel check-in. |
| Checkout | Pending | No hotel checkout. |
| Housekeeping | Pending | No housekeeping. |
| Room status tracking | Pending | No room status. |
| Room turnover management | Pending | No turnover workflow. |

## Pharmacy

| Capability | Status | Evidence |
| --- | --- | --- |
| Prescription management | Partial | Stores can enable prescription upload. Orders store an optional prescription ID and file. Products are not marked prescription-only. |
| Medicine dispensing workflow | Partial | Order detail shows the attached prescription for staff while fulfilling. There is no separate dispense status. |
| Medicine-specific inventory | Partial | Lot inventory, stock, and expiry exist. Medicine attributes such as strength or schedule are absent. |
| Batch tracking | Completed | Product lots store lot code, quantity, blocked, sold, manufacture date, and expiry. |
| Expiry checks | Completed | Lots store expiry. Checkout allocates available lots in FEFO order. |
| Prescription-linked dispensing records | Partial | The order keeps the prescription ID and uploaded file. |
| Eligible staff dispensing permissions | Pending | Roles cover POS and catalog. No pharmacist dispense grant. |

## Clinic

| Capability | Status | Evidence |
| --- | --- | --- |
| Patient records | Partial | Customer records exist. They are not clinical patient charts. |
| Clinical notes | Pending | No clinical notes. |
| Document management | Pending | No clinical document store. |
| Practitioner scheduling | Completed | Service bookings schedule a practitioner or store employee, with duration, slots, and overlap checks. |
| Patient consent management | Pending | No consent records. |
| Patient data access controls | Partial | Tenant and role scope apply to customers. There is no clinical access model. |
| Audit history | Completed | Durable audit events cover login, denials, and mutating API actions. |

## Shared reusable modules

| Capability | Status | Evidence |
| --- | --- | --- |
| Public storefront | Completed | Signed-in customers browse branch catalogs, availability, cart, and history. Express Saloons also has a read-only public catalog. Services from unlinked stores appear when their coverage matches the customer's location. |
| Scheduling and capacity | Completed | Customer slots use store hours, 15-minute holds and a waitlist. /scheduling lists hours, holds, waitlist offers and the staff rota. |
| Quotes and payments | Completed | Cash quotes keep versions, expiry, deposit, paid amount and balance. Local Chrome verified Q-1-1 through deposit. |
| Serialized inventory | Completed | Serials sit beside lot stock with register, reserve, sell, transfer and history. Local Chrome transferred SN-TRANSFER-1 between NVC stores. |
| Job cards | Completed | Job cards cover intake, estimate, customer approval, status history and handover. Local Chrome verified Verify intake. |
| Notifications | Completed | Customer Updates lists booking, quote, job and waitlist notices. A reminder job wrote tomorrow's confirmed booking. |
| Branch reporting | Completed | The Branches tab of /reports compares stores for the chosen period and lists all-time open jobs and live quotes. |

## Release and verification still open

| Item | Status | Evidence |
| --- | --- | --- |
| Paid pickup refund live path | Partial | Refund API exists. Live Kavya owner refund stayed disabled without `order.refund`. |
| Live CSR walk-in completion | Pending | No live customer service rep account was available. |
| Gateway captured payment | Partial | POS can place a pending Razorpay or Stripe order. Live capture needs real sandbox keys. |
| GST signed-in verification | Partial | Owner GST screens were checked in Chrome. Platform GST settings and a taxed sale remain open. |
| Express Saloons packages and branch setup | Partial | 54 services per local branch exist. Eight packages still need inclusions and selling terms. |
| Native seller push | Deferred | User deferred native seller push before implementation. |
| Cash-first release gate | Pending | Paired CI, staging and isolated tenant verification remain open. |
| Customer relationship and delivery live pass | Partial | Seller activity, two-way chat, coupon assignment and customer delivery through the delivery steps still need a live signed-in check. |
| Store offering insights live pass | Partial | Offering insights queries ran against the local database and both pages were checked in a sample-data preview. A live signed-in check remains open. |
| Business analytics live pass | Partial | Analytics queries ran against the local database and the screens were checked in a sample-data preview. A live signed-in check remains open. |
| Professional selection live pass | Partial | Catalog professional selection was checked with unit tests and a sample-data preview. A live signed-in check remains open. |
| Service coverage live pass | Partial | Coverage setup and discovery were checked with unit tests and a sample-data preview. A live signed-in check remains open. |
| Store staff and store tab live pass | Partial | Store staff navigation and the store Orders, Personnel and Customers tabs still need a live signed-in check. |
| Paid add-on duration policy | Completed | Stores choose extension or parent duration with staff lengthening. Focused tests passed. A live signed-in browser check remains open because the known local logins were rejected. |
| Delivery fees, areas and paid refunds live pass | Partial | Fee, area and refund paths are implemented. A live signed-in check remains open because the known local logins were rejected. |
