# Domain and decisions

## POS customer credit (2026-12-30)

- Cash stays the default POS tender. Credit is a store capability, enabled by default, and can be switched on `/capabilities`.
- A credit sale needs a saved checkout customer. Guest or unsaved names are rejected.
- Recording credit marks the order payment completed with the payable so existing complete and invoice gates still work. The unpaid amount stays on the customer ledger until a later repayment.
- A repayment cannot exceed the outstanding balance. Customer save keeps the existing credit balance.
- Cancel of an unfinished recorded credit sale reverses the ledger. A completed recorded credit sale cannot be cancelled like paid cash.

## Salon booking follow-ups (2026-12-29)

- A professional price applies only when `PROFESSIONAL_PRICING` is enabled. The booked price is stored on the booking and used for later invoicing.
- A paid add-on is an optional extra on one base service. The booked extra price is kept even if the pairing is later changed or disabled. Subscription visits do not include extras.
- Each store chooses the paid add-on duration policy with `ADD_ON_EXTENDS_DURATION`. The default keeps the parent duration for customer bookings, and staff can lengthen the visit on create or edit. When the store enables extension, selected add-on service durations lengthen slots, holds, staff availability and conflicts. Staff can still lengthen an extended visit further.
- A package visit can assign a different professional to each service. Each professional is reserved for the full appointment window.
- Customer rebooking creates a new visit. It does not copy the original booking id or payment.
- Visit feedback is one rating and comment per completed booking, saved by the customer who owns it.
- Customer employee lists include only bookable staff accounts. A disabled login cannot be selected.

## Store offering insights (2026-12-28)

- Offering category, brand and business type come from the linked catalog product or service and are served under `store_product.read` or `store_service.read`.
- Sales figures need `order.read` and booking figures need `booking.read`.
- Period sales count settled orders. Today's orders include open orders and exclude cancelled, rejected, expired, failed and returned ones.
- Cancelled and rejected bookings are excluded. Upcoming bookings are open bookings after today.
- Activity figures and rankings follow the filters applied to the list.

## Business analytics (2026-12-28)

- Reports are computed on the server for one currency at a time. Revenue and average order value use settled orders.
- Growth compares with the same number of days immediately before the period. All time has no comparison.
- A business report covers the caller's stores in that business even when another store is active.
- Customers are counted once across stores by user account, then phone number. Sales without a known customer are guest sales.
- Returning customers bought more than once. Retention is the share of previous-period buyers who bought again.
- Cash on a delivery order is cash on delivery. Pending payments count only open orders.
- Top customers need `customer.read`, bookings need `booking.read` and subscriptions need `subscription.read`.
- Low stock means fewer than 5 available units unless a reorder point is set.

## Professional selection (2026-12-28)

- Catalog bookings use the store's existing `customerMayChooseEmployee` setting. Choosing a professional is optional.
- Only employees free for the full service duration, on shift, not on leave and eligible for the service are offered.
- When a customer reschedules without naming an employee, the current one stays if free. Otherwise the store assigns again.

## Service coverage (2026-12-28)

- Coverage is set on the catalog service. A store offering inherits it unless it has its own. No coverage means linked customers only.
- `CITY` matches the customer's city. `AREA` matches one listed area or pincode, and the city when one is set. `DISTANCE` matches within the service radius, up to 500 km, and within the customer's maximum distance.
- Place names match ignoring case and extra spaces. Distance uses coordinates.
- Linked-store services are always listed. Other stores need active bookings, and the shopper needs an active customer record elsewhere and none at that store.
- Booking a discovered service rechecks coverage and creates a customer record at that store.

## Customer coupon assignment (2026-12-28)

- Assigning an existing coupon or promotion creates a personal copy for one customer and one store. The original promotion is unchanged.
- `coupon.assign` belongs to `BUSINESS_OWNER`, `BUSINESS_ADMIN`, `STORE_OWNER`, `STORE_ADMIN` and `STORE_MANAGER`. Custom coupons still require `coupon.create`.
- Active promotions can be assigned. Draft promotions also require `coupon.update`. Paused, expired, revoked and already personal promotions are excluded.
- The copy keeps the original benefit and item targets, cannot exceed the original per-user limit or end date, and cannot be assigned twice while an identical copy is active.

## Catalog menu placement (2026-12-29)

- Product catalog and Service catalog remain master records for store offerings. Offering create still reads the catalog with `product.read` or `service.read`.
- System Admin keeps `/manage-products` and `/manage-services` in the sidebar. Business and store roles open those pages from Store Offered Products and Store Offered Services when they can open the catalog route.
- Catalog request and approval is still unimplemented.

## Store staff access (2026-12-28)

- Store staff are restricted users with assigned stores and none of `SYSTEM_ADMIN`, `BUSINESS_OWNER`, `BUSINESS_ADMIN` or `BUSINESS_MANAGER`. Business-level roles keep their existing navigation.
- For store staff, Categories, Business, Stores and the product and service catalogs require a create, update or other management permission for that area. Existing permissions are reused. Product and service catalogs are reached from the store offering pages.
- `store.read` stays on floor roles because it supplies store names. `category.read` stays on catalog managers for catalog filters. `product.read` is granted only to staff roles that manage the catalog or add store products.
- Store staff with exactly one business and one store have that scope applied automatically and do not see business or store pickers.

## Customer relationships (2026-12-28)

- Customer records are treated as the same person only when they share a login (`customers.user_id`).
- The vendor profile covers every business where the user has a staff role with `customer.read` and `order.read`. Coupons can be issued only for stores in the active workspace.
- The customer view covers one seller store and only the signed-in customer's records.
- Personal coupons are store-scoped CART promotions with a `CUSTOMER` target. Only staff checkout and the customer's own pickup or delivery checkout can redeem them.
- Customers rate products, services, packages and deliveries from completed orders. Store ratings reuse `customer_seller_rating`.
- Chat read state is shared by all staff of a store. Only customer-sent messages create seller inbox alerts.
- Chat is one thread per customer and store. Spend and savings count completed orders only.

## Staff home delivery (2026-12-28)

- A home delivery is a non-pickup order with delivery details, placed by staff checkout or by the customer app. It needs a registered customer with a phone number, an address of up to 255 characters and at least one product or package.
- Staff move it through ORDER_ACCEPTED, ORDER_PACKED, READY_FOR_DISPATCH, DELIVERY_ASSIGNED, OUT_FOR_DELIVERY and DELIVERED. Assignment requires a delivery person or courier. An order out for delivery can return to READY_FOR_DISPATCH.
- Cash can be collected at any open delivery step. DELIVERED requires full payment and OUT_FOR_DELIVERY.
- Unpaid deliveries can be cancelled before dispatch. The address can be changed before dispatch.
- The delivery address is hidden from users without `customer.read`.
- Each store sets its own delivery fee. The default is 0. The fee is a cash charge added after goods pricing and is not given a GST rate.
- A store may list delivery areas or pincodes. An empty list keeps delivery open to any address. When the list is set, the address must include one listed area or pincode.
- A fully paid cash delivery can be refunded and cancelled before it goes out for delivery. After dispatch, refunds stay unavailable until a return policy is set.

## Salon staff availability (requested 2026-12-28)

- Until a store saves any `employee_shift`, employees stay available during store hours.
- Leave blocks that employee for the saved date. A shift covers an appointment only when start is at or after shift start and finish is at or before shift end. Weekday is ISO 1=Monday.
- Service eligibility applies only when that store service has at least one mapped employee. Booking `staff_id` is `membership.id`.
- Reads use `booking.read`. Writes use `booking.update`. Existing booking assignment stays in place.

## Shared modules (requested 2026-12-28)

- Public storefront stays the existing customer catalog. Shared gaps are scheduling capacity, cash quotes, serialized inventory, job cards, customer notices and branch reporting.
- Customer slots use parsed store hours and fall back to 09:00-18:00. A customer hold lasts 15 minutes. Waitlist rows can be offered by staff.
- Quotes are cash-first: versions, expiry, deposit, paid amount and remaining balance. No new gateway capture.
- Lot stock stays. Serials add unique codes, reservation, sale, same-business transfer and event history. A store that already recorded an event for a serial can still read that history after the item moves.
- Job cards keep intake, estimate, customer approval, status history and handover.
- Customer notices cover booking placement, confirmation, cancel, reschedule, quote, job and waitlist events. A reminder job writes tomorrow's confirmed or accepted bookings.
- Branch reporting is limited to stores the caller can access.

## Lifecycle and payment statuses (requested 2026-12-27)

- Order lifecycle, booking lifecycle and payment status are independent. Payment never uses order names such as BLOCKED or COMPLETED, and order or booking rows never use PAID.
- Product pickup uses ORDER_PLACED, ORDER_ACCEPTED, ORDER_INITIATED, ORDER_PACKED, READY_FOR_PICKUP, PICKUP_INITIATED and PICKUP_COMPLETED. Product delivery uses ORDER_PLACED through DELIVERED. In-store POS sales still complete as COMPLETED.
- In-store booking uses BOOKING_PLACED, BOOKING_ACCEPTED, BOOKING_CONFIRMED, CUSTOMER_ARRIVED, SERVICE_INITIATED, SERVICE_COMPLETED and BOOKING_CLOSED. Home booking inserts STAFF_ASSIGNED, STAFF_DISPATCHED and STAFF_ARRIVED. Online/remote names exist for SESSION_INITIATED, SESSION_IN_PROGRESS and SESSION_COMPLETED.
- Payment uses PAYMENT_PENDING, PAYMENT_INITIATED, PAYMENT_PARTIALLY_PAID, PAYMENT_COMPLETED, PAYMENT_FAILED, PAYMENT_REFUND_INITIATED, PAYMENT_PARTIALLY_REFUNDED and PAYMENT_REFUNDED. Gateway transaction rows keep provider COMPLETED and sync PAYMENT_* onto payment_info.
- Live cash-first writes: POS place ORDER_ACCEPTED, pickup place READY_FOR_PICKUP, booking create BOOKING_PLACED, cash receipt PAYMENT_COMPLETED. Legacy CREATED, BLOCKED, PAID, PENDING, CONFIRMED and IN_PROGRESS remain readable aliases. V57 remaps stored rows. [Testing](TESTING.md#lifecycle-and-payment-statuses)
- Completion writes `PICKUP_COMPLETED` for a customer pickup, `DELIVERED` when the order has delivery info, and `COMPLETED` otherwise. Store metrics and customer rating eligibility count those three as settled sales.
- Cash receipt is accepted on `ORDER_PLACED`, `ORDER_ACCEPTED`, `ORDER_INITIATED`, `ORDER_PACKED`, `READY_FOR_PICKUP`, `PICKUP_INITIATED` and `READY_FOR_DISPATCH`. Cancellation is allowed on `ORDER_PLACED`, `ORDER_ACCEPTED`, `ORDER_INITIATED`, `READY_FOR_PICKUP` and `ON_HOLD`, subject to the paid-order rule.
- Every open booking status blocks the assigned staff slot. `SERVICE_COMPLETED`, `SESSION_COMPLETED`, `BOOKING_CLOSED` and `CUSTOMER_NO_SHOW` consume a subscription visit. Customers may cancel or reschedule only `BOOKING_PLACED`, `BOOKING_ACCEPTED`, `BOOKING_CONFIRMED` and `RESCHEDULED` bookings.

## Customer home delivery (requested 2026-12-27)

- First slice is cash on delivery. Placement writes ORDER_ACCEPTED with PAYMENT_PENDING. Staff then use the staff home delivery steps to reach DELIVERED. Delivery carts accept coupon codes.
- Linked-store pickup stays. Customer catalog also lists other active stores with DELIVERY enabled.
- Delivery requires an address and an existing customer phone. An unlinked store gets a new store customer copied from the signed-in shopper, with email left empty because customers.email is globally unique. Local Chrome provisioned that LBNagar customer on Order #3.
- Capability DELIVERY defaults to enabled. V58 stores orders.customer_delivery. Booking cash refund rejects customer delivery orders. V70 stores the store delivery fee, optional areas and the fee charged on each order. Local Chrome on temporary NVC stock completed one cash delivery as DELIVERED. [Testing](TESTING.md#customer-home-delivery)

## Online/remote booking (requested 2026-12-28)

- First slice adds booking location ONLINE and service visit location ONLINE. Existing STORE, HOME and BOTH stay unchanged. BOTH remains store or home.
- Customer self-service and staff walk-in can both place an ONLINE booking. Services from unlinked stores appear only when their coverage matches the customer's search location.
- ONLINE needs no address. Existing slot search, duration cap and staff overlap rules apply. BOOKINGS must be enabled. HOME_VISITS is not required.
- Walk-in remote sessions use the same cash rules as store and home: pay now or pay after completion. Subscription visits stay prepaid and consume quota the same way.
- Staff lifecycle for ONLINE is BOOKING_PLACED, BOOKING_ACCEPTED, BOOKING_CONFIRMED, SESSION_INITIATED, SESSION_IN_PROGRESS, SESSION_COMPLETED, then BOOKING_CLOSED.
- Staff may save an optional meeting link or note. The customer can see it after the booking is confirmed. A missing link does not block start or completion.
- Out of this slice: video hosting, mixed store/home/online service locations, and listing remote services from unlinked stores.
- Implemented 2026-12-28. V60 stores `booking_details.meeting_link`. Customer home and shop hide that value until BOOKING_CONFIRMED or a later session status. Local Chrome hid a saved link on BOOKING_ACCEPTED and showed it after BOOKING_CONFIRMED. A sold-seat customer also booked a prepaid ONLINE visit from Subscriptions with no second cash charge. [Testing](TESTING.md#online-remote-booking)

## Customer dashboard

V51__customer_wishlist.sql keys entries by user, store, kind and offering. Explicit customer store links take precedence over business-wide links. Pickup reserves stock with cash due at collection. `POST /pickup` takes one product, and `POST /pickup/cart` takes 1–100 distinct lines from one store. Ordinary visits use configured duration and locations. Home visits require phone and address.

Customer appointment slots run from 09:00 to 18:00 in 30-minute steps. A store decides whether customers may choose an employee (off by default) and how many hours before the appointment a customer may still cancel or reschedule (2 by default). A customer reschedule sets `RESCHEDULED`. A prepaid walk-in booking (an order item with no invoice) can be cancelled only by staff, who refund the cash.

Lot receipts count settled sales. For a package line, each component unit earns `package price × component selling price ÷ total component value`, and the line's discounts follow the same share. The component selling price is stored as `unitPrice` in the package contents snapshot at sale time.

Product and service order line IDs are read as store offering IDs in the selling store, falling back to the business catalog ID. Pricing and GST lookup use the same order.

ProductSellingPriceResolver uses the first available priced lot in FEFO order, then the stored store offering price (store_item_price type 3). Service checkout uses the stored store offering price. Creating a store product or service copies the catalog amount onto the offering unless the store enters a different price. Later catalog amount changes do not rewrite the stored offering price. A priced offering cannot be reassigned to a different store or base product. An offering with no lots sells at the stored store price and skips inventory reservation.

## Store currency

Use the assigned ISO country and Java currency mapping. Unassigned stores and historical records default to INR. Checkout uses hundredths, so the picker excludes currencies with other precision. Assignment does not convert prices. Review numeric prices before selling in the new currency.

## Store subscriptions (requested 2026-12-25)

- A store subscription package is separate from a one-time POS package. Existing package item type 4, catalog services and staff bookings stay unchanged.
- Phase 1 is cash-first and uses existing `subscription.create`, `subscription.read`, `subscription.manage` and `subscription.cancel` grants for business owner, store owner, store admin and store manager. Phase 2 lets staff book HOME visits when the store service supports home.
- Catalog and store services store `visitLocation` STORE, HOME or BOTH. Existing rows default to STORE. A booking location is STORE or HOME. HOME requires an address and a customer phone. The assigned employee cannot overlap another open booking; duration defaults to 30 minutes. Subscription quotas apply to home visits the same way as in-store visits. [Verification](TESTING.md#staff-home-visits)
- Locked defaults: cash sale, manual renewal, shared visit quotas across seats, cancel restores a reserved visit, no-show uses a visit, unused visits expire with the term, the buyer is seat 1, and the store assigns the employee on the booking.
- Flexible later: package-editable services, unlimited or quota visits, term prices, seat count, terms text, later employee choice, and later visit location.
- Package create offers Monthly Care, Unlimited Care, Family Care and Flexible Package. Flexible Package leaves services, quotas, seats, terms and prices editable before save. The saved package list is the pick list for selling. [Verification](TESTING.md#subscription-package-create-options)
- Sale writes order item type 5 with `termMonths`, records cash, completes the order and generates an invoice. Booking create reserves a visit. Cancel or delete restores it. Complete or no-show consumes a limited visit. [Verification](TESTING.md#store-subscription-packages)
- Completing a booking attaches an invoice. A subscription visit reuses the subscription sale invoice and does not charge the visit again. A walk-in visit places a cash service order at the current selling price, records that cash, completes the order and generates a new invoice. V45 stores `booking_details.invoice_id`. [Verification](TESTING.md#booking-invoice-after-completion)
- One booking can request more than one store service. V46 stores those services in `booking_service` and keeps `booking_details.service_id` as the first service. A subscription booking reserves one visit per selected service. Completing a walk-in booking invoices every selected service. A walk-in can collect cash at booking or when the booking is completed. Cancel of a paid unfinished walk-in refunds that cash. A subscription customer already paid at sale. Invoice is still generated on completion. [Verification](TESTING.md#walk-in-pay-at-booking)
- Manual renewal records a new cash sale, marks the previous subscription RENEWED, and starts the new term the day after the previous end date. Remaining seats can be assigned later. New Booking shows remaining visits after reserved bookings and the backend create error. [Verification](TESTING.md#subscription-renewal-extra-seats-and-booking-quota-errors)

## Store packages (requested 2026-12-24)

- A package is a collection of store products, services, or both. Each line has its own quantity.
- Suggested package price is the sum of current item selling prices times quantity. Product selling price follows `ProductSellingPriceResolver`, and purchase cost follows the first available priced FEFO lot. Service minimum cost is the package analog of product purchase cost. Package purchase cost is quantity times product purchase cost plus quantity times service minimum cost.
- Catalog services store minimum cost, MRP and selling price. Selling price cannot be below minimum cost.
- Package totals are purchase cost, MRP, selling price and discount against the package price. Discount is MRP total minus package price, not below zero.
- Package price can be edited. If a component price changes and the package price still equals the previous suggested price, the package price follows the new suggested price. The business is asked to review or edit the price.
- Package creation searches products and services offered by the active store, matching store names and business catalog names. The catalog list stays closed until a search, then matching items can be multi-selected. Show as product, service and package checkboxes choose catalog display. A package may have an expiry date. POS sells an active, unexpired package at the current package price as order item type 4 and allocates product component quantities from lots. Place-order snapshots the package products, services and per-package quantities onto the order line. Invoice generation copies that snapshot. Later package edits do not rewrite historical orders or invoices. [Verification](TESTING.md#order-and-invoice-package-contents)

## Lot and offering stock counts (requested 2026-12-24)

- Offering and lot stock show total quantity, blocked quantity, sold quantity and remaining quantity. Remaining is total minus blocked minus sold. Inactive lots contribute no remaining stock.
- Store Offered Products reads those counts from store inventory. Manage Lots and Product Details read them from each lot and use the same lot columns for purchase cost, MRP, selling price and received sales. Manage Lots defaults to all products, groups lots under each product, and keeps those groups collapsed until the product is clicked. [Verification](TESTING.md#manage-lots-grouped-products)

## Lot purchase cost and sales received (requested 2026-12-24)

- Lot lists show purchase cost only after the operator opens the info icon. The dialog includes unit purchase cost, quantity and entire lot price.
- Add Lot keeps entire lot price equal to quantity times purchase cost. Entering entire lot price sets purchase cost to that amount divided by quantity. The saved lot field remains unit purchase cost.
- Each lot row shows the amount received so far from completed sales of that lot. The info dialog lists quantity-by-price lines such as `10x120`. A line with a discount shows the original selling price and the discount, for example `3x35 (-5 discount)`. The line amount is quantity times selling price minus that discount. Line discounts and the item’s share of a bill discount are both included. The sum of the line amounts is the received total. [Verification](TESTING.md#lot-sales-discount)

## Catalog and lot MRP (requested 2026-12-23)

- Catalog products, catalog services and product lots may store an optional MRP. Selling price stays independent. When both MRP and selling price are present, selling price cannot exceed MRP. MRP cannot be negative.
- Product and service surfaces show MRP and a discount percent derived from MRP versus the current selling price. Zero percent is hidden. Checkout and promotions continue to use the current selling price.
- When a product selling price comes from a FEFO lot, that lot’s MRP is used if present. Otherwise the catalog MRP is used. [Verification](TESTING.md#catalog-and-lot-mrp)
- Store service offering MRP is the catalog master MRP. Changing MRP from Store Offered Services updates that catalog service. Selling-price history is stored per store service or product lot. MRP changes are not versioned in price history. [Verification](TESTING.md#lot-service-price-and-history)

## Assigned-store catalog business types (requested 2026-12-23)

- Manage Products and Manage Services start with every business type used by the stores assigned to the signed-in user in the active business. Multiple assigned-store types are all selected.
- Add Product and Add Service use the same defaults. Edit keeps the saved record types. Clear all filters still shows the unfiltered catalog. [Verification](TESTING.md#assigned-store-business-type-defaults)

## Catalog multi assignment (requested 2026-12-23)

- A catalog product may belong to multiple business types, categories and brands. A catalog service may belong to multiple business types, categories and brands. Older readers use the primary business type and, for products, the primary brand. Service brands have no primary assignment.
- List filters match a row when it has any selected value in that dimension. Active dimensions combine together.
- Existing single-ID write fields remain accepted. [Verification](TESTING.md#catalog-multi-select)

## Manual sale-time discounts (owner approved 2026-12-20)

- Require order.discount in the store's owning business for explicit manual discount claims, plus order.create in that same business for placement or order.create/coupon.read for preview. BUSINESS_OWNER and SYSTEM_ADMIN receive the new permission through RBAC seed; other roles may receive an explicit grant. Coupon-only POS remains available to existing users.
- Evaluate eligible promotions first. Allocate promotion bill discount proportionally across post-promotion-line amounts; then apply each manual fixed or percentage line discount to the remaining line value. Apply fixed or percentage manual bill discount to the remaining cart and proportionally allocate it. Round monetary discounts and allocations to two decimal places at each stage. Calculate GST from each discounted line base using the existing included or extra treatment.
- Recompute manual inputs and tax using current server prices on both preview and placement. Reject unknown types, negative amounts, percentages exceeding 100% and fixed discounts exceeding the remaining price. Persist actual combined line and bill discounts and the manual type when applied. Manual amounts do not count as promotion redemptions. [Verification](TESTING.md)


The code and route names indicate a business/store administration and commerce domain with catalog, inventory, customers, bookings, promotions, orders, payments and invoices. These are discovery labels. Approved roles, scope rules, lifecycle transitions and workflow outcomes are pending evidence.

Current observed structure places the Spring service and dashboard in separate Git roots. This workspace-level knowledge base and six thin adapters are the initialization decision for `CTX-001`. Existing architecture and business rules require source or owner evidence before recording them as decisions.

For future decisions capture the task ID, date, decision owner, approval status, context, options considered, decision, consequences, and supporting paths. For business rules capture the authorizing requirement, relevant roles and scope, state transitions, enforcement locations and verification evidence.

## Cash and gateway checkout (requested 2026-12-24)

- POS checkout keeps cash as the default tender and also offers Razorpay and Stripe. Cash still records an explicit receipt. Gateway orders stay pending until provider evidence is verified: Razorpay checkout signature plus a captured or authorized payment of the saved amount, or a Stripe Checkout session whose payment status is paid.
- The confirm endpoint is not used by POS and cannot mark a payment paid. It returns an already completed payment and rejects any other status. Provider verification cannot reopen a refunded payment. Webhooks move a payment forward only: a completed payment accepts only refunds, a partial refund accepts only a full refund, and a full refund is final. A failed attempt can still be followed by a successful capture. An unpaid Stripe checkout session stays in progress. Placeholder Razorpay or Stripe keys fail initiation and leave the order unpaid. Paid cash and paid gateway orders cannot be cancelled without a refund flow. Enabling gateway checkout does not by itself mark the platform as collecting consideration for TCS. [Verification](TESTING.md#cash-and-gateway-checkout)

## GST compliance flow (requested 2026-12-24)

- Platform GST configuration records the operator GSTIN, whether the platform collects consideration, and the TCS rate. Default local cash POS does not collect consideration, so TCS stays zero. TCS applies only when the platform collects consideration for taxable supplies by another registered seller. Unregistered sellers and exempt, nil or non-GST supplies are excluded. Composition goods sold intra-state still attract TCS. TCS is 1% of taxable value excluding GST, split as CGST/SGST or IGST, and is deducted from seller settlement rather than added to the customer payable. [CBIC e-commerce FAQ](https://cbic-gst.gov.in/hindi/sectoral-faq.html) · [ONDC tax guidance](https://resources.ondc.org/guidanceontax)
- Business GST configuration stores GSTIN, taxpayer type, state, enrolment number and PAN. A regular or composition seller needs a GSTIN. An unregistered seller needs an enrolment number. Regular sellers cannot charge GST until a GSTIN is configured. Composition and unregistered sellers issue a bill of supply, cannot collect GST, and cannot make inter-state supplies.
- Products store HSN and services store SAC, plus taxable, exempt, nil or non-GST classification. Checkout copies those values onto the order line. In-store place of supply is the store GST state, otherwise the business state. Intra-state supplies use CGST and SGST. Inter-state supplies use IGST. An unset taxpayer type keeps the existing POS GST treatment so current checkout remains usable until the seller is configured.
- Invoices snapshot seller name, GSTIN, address, state, place of supply, HSN/SAC, taxable value, TCS and seller settlement. [Testing](TESTING.md#gst-compliance-flow)

## POS GST valuation

- Authorized catalog editors configure the GST treatment (none, included, or extra) and the applicable IGST rate or CGST and SGST/UTGST rates for each business product or service. V27 stores these nullable defaults. Store offerings inherit the linked master defaults and POS preloads them when adding a new cart line. Existing catalog records without configuration begin with no GST. POS operators may edit each line for that sale, with any change remaining in the cart and order snapshot. Classification, place of supply, exemptions and statutory invoice eligibility depend on the business configuration and applicable rules.
- Apply accepted sale-time line discounts and proportionally allocate accepted bill discounts to line amounts after line discounts. The invoice snapshots these discounts. For included GST, the backend divides by 100 plus the combined rate and calculates each supplied component separately. Extra components use the discounted base and are added to payable. The same server calculation drives preview and checkout. [CBIC Rule 35](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf#page=34) · [CBIC sectoral FAQ](https://cbic-gst.gov.in/hindi/sectoral-faq.html)

## DEV-006 · Product selling price and FEFO · 2026-12-19

- Decision owner: project owner. Approved during the catalog/checkout identity verification.
- The first available first-expiry-first-out (FEFO) lot with a current selling price sets the price for the entire order line. Skip unpriced lots for price selection. If no available lot has a current selling price, use the stored store offering price.
- Catalog, product detail and checkout use the same scoped offering/lot relationship. The current price is fixed on the order line even when the requested quantity spans several lots, and later orders recalculate using the next available lot.
- Stock allocation follows the same FEFO ordering. Equal expiry timestamps use lot ID as a stable tie-breaker, undated lots come last, and direct lot price records use the actual lot ID.
- Alternatives considered were per-allocation pricing with split totals and a single store-offering selling price. The approved rule fits the current POS single unit-price model. [Testing](TESTING.md)
