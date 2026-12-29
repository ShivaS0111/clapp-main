# API to UI mapping

### Visit feedback, membership history and rebooking

`VisitFeedbackForm` saves `PUT /api/customer-app/bookings/{id}/feedback`. `GET /api/customer-app/home` returns `visitFeedback`, membership terms and visit history. `RebookVisit` uses current offers or the active subscription seat, `GET /api/customer-app/slots` and `/employees`, then `POST /api/customer-app/bookings`. Slot search is read-only. Package bookings use the full service window.

### Package staffing, add-ons and professional prices

`BookingManagementPage` sends `serviceStaff` on `POST /api/booking-details` and updates assignments with `PUT /api/booking-details/{id}/package-staff`. Staff can lengthen an open booking duration with `PUT /api/booking-details/{id}`. Scheduling reads and saves add-ons at `/api/shared/stores/{storeId}/add-ons` and professional prices at `/api/shared/stores/{storeId}/staff-prices`. `CustomerShop` loads `/api/customer-app/add-ons` and sends `addOnIds` with a paid booking. Slot, employee and hold requests include the selected add-ons so an extending store uses the longer window. `PROFESSIONAL_PRICING`, `SERVICE_ADD_ONS` and `ADD_ON_EXTENDS_DURATION` appear in `GET /api/me/context` `disabledCapabilities`. `/capabilities` labels the duration choice as extend by add-on durations or keep the parent duration.

### Store offering filters and insights

`useOfferingInsights` on `StoreOfferedProductPage` and `StoreOfferedServicePage` loads `GET /api/offering-insights/products` or `/services` with `storeIds`, `from`, `to` and `today`. `ServiceManagementPageNew` uses the services endpoint for booking and rating totals. `ProductManagementPage` sums stock from the store product and inventory lists.

### Business analytics

`AnalyticsView` and `AnalyticsSummary` load `GET /api/analytics` with `businessId`, `storeId`, `from`, `to`, `granularity` and `currency`. The PDF button downloads `GET /api/analytics/pdf` with the same parameters, and CSV is built in the browser.

### Professional selection on catalog booking

Service offers from `GET /api/customer-app/shop` include `chooseEmployee`. `RequestForm` loads `GET /api/customer-app/employees` with `storeId`, `date`, `time`, `serviceId` and `durationMinutes`, and sends the choice as `staffId` on `POST /api/customer-app/bookings`. `PUT /api/customer-app/bookings/{id}/reschedule` without `staffId` keeps the current employee when they are free.

### Service coverage

`ServiceCoverageFields` in `ServiceModal` and `StoreOfferedServiceModal` sends `coverage` on `POST /api/business-service`, `PUT /api/business-service/{id}`, `POST /api/store-service/save` and `PUT /api/store-service/{id}`. Omitting it keeps the stored value, and store offerings send `INHERIT` to follow the catalog service. `ServiceSearchPreferences` passes `city`, `area`, `latitude`, `longitude` and `maxDistanceKm` to `GET /api/customer-app/shop`, whose offers include `coverage` and `distanceKm`. `RequestForm` sends the same preferences as `search` on `POST /api/customer-app/bookings` for unlinked services. `GET /api/customer-app/slots` and `/employees` accept an unlinked store when `serviceId` names a discoverable service.

### Store orders tab

`StoreOrders` renders `GET /api/orders/store/{storeId}` with the shared `OrderCard` and cancels through `POST /api/orders/{id}/cancel`.

### Customer coupon and promotion assignment

`CouponPanel` lists offers from `GET /api/customers/{id}/coupons/available?storeId=` and assigns one with `POST /api/customers/{id}/coupons/assign`. Both need `coupon.assign`. Overview places include `canAssignCoupon`, and `/customers/{id}?coupon={storeId}` opens the form for that store.

### Customer overview bookings, subscriptions and payments

`GET /api/customers/{id}/overview` and `GET /api/customer-app/sellers/{storeId}/overview` return named bookings with an ISO `date`, a `subscriptions` list (null for staff without `subscription.read`) and `paymentInfo` on each order. `ServiceActivity` renders them.

### Audit event date range

`AuditEventsPage` sends optional `from` and `to` ISO dates to `GET /api/audit-events`. The backend applies that inclusive range before the limit, within the caller's existing visibility scope.

### Store Personnel and Customers tabs

`StorePersonnel` reads `GET /api/employees/store/{storeId}` (`user.read`), which now returns `roleNames`, `roleIds`, `storeIds` and `businessWide`. It writes through `POST /api/employees`, `PUT /api/employees/{id}` and the activate and deactivate endpoints. `StoreCustomers` reads `GET /api/customers/store/{storeId}` and writes through the customer create, update and delete endpoints.

### Chat notifications and unread counts

`useUnreadMessages` reads `GET /api/customer-messages/unread` for staff and `GET /api/customer-app/messages/unread` for customers. `ChatPanel` marks messages read with `POST /api/customers/{id}/messages/read` or `POST /api/customer-app/sellers/{storeId}/messages/read` using `{ storeId, upTo }`. `SellerAlerts` shows `message` entries from `/api/me/seller-notifications`.

### Customer relationship pages

`/customers/:customerId` uses `GET /api/customers/{id}/overview` (`customer.read` and `order.read`), `POST /api/customers/{id}/coupons` (`coupon.create`) and `POST /api/customers/{id}/messages` (`customer.update`). The customer app's seller **My activity** view uses `GET /api/customer-app/sellers/{storeId}/overview`, `POST .../messages` and `PUT .../ratings`. POS preview sends `customerId` to `POST /api/promotions/preview`, and `POST /api/customer-app/pickup/cart` accepts `couponCode`.

### Staff home delivery

POS checkout sends `deliveryInfo.address` with `POST /api/orders/new`. `DeliveryPanel` on `/orders` and `/deliveries` uses `PUT /api/orders/{id}/delivery` for the address and `POST /api/orders/{id}/delivery/status` with `status`, `courierService` and `trackingNumber`. Both require `order.update`. Cash and completion use the existing `cash-receipt` and `complete` endpoints. `/deliveries` reads and saves `GET` and `PUT /api/delivery-rules/{storeId}`. Paid cash deliveries before dispatch use `POST /api/orders/{id}/delivery-cash-refund` with `order.refund`.

### Salon staff availability

GET `/api/shared/stores/{storeId}/rota` feeds the staff shifts, leave and eligibility section on `/scheduling`. POST and DELETE shift and leave routes, and POST eligibility, use `booking.update`. Customer GET `/api/customer-app/slots` and `/employees` accept optional `serviceId`. Local Chrome saved no extra rota rows in the browser after the API setup, listed the existing shifts and leave, removed leave, and showed the remaining customer times. [Testing](TESTING.md#salon-staff-availability)

### Shared modules

GET `/api/shared/stores/{storeId}/hours`, holds and waitlist feed `/scheduling`. Quote, serial and job-card staff routes feed `/quotes`, `/serials` and `/job-cards`. GET `/api/shared/businesses/{businessId}/branch-report` feeds `/branch-reports`. Customer GET `/api/customer-app/notifications`, quotes, job-cards and waitlist feed the Updates tab. POST `/api/customer-app/holds` runs before customer booking. Serial history can be read from a store that already recorded an event for that serial, so Find on the sending store still shows transfer history after the item moves. Local Chrome transferred SN-TRANSFER-1 to LBNagar and listed the reminder notice on Updates. [Testing](TESTING.md#shared-modules)

### Online/remote booking

Catalog and store service writes accept `visitLocation` ONLINE. Booking create and customer booking accept `locationType` ONLINE with no address. Booking reads return `meetingLink`. Customer home hides `meetingLink` until the booking is confirmed. `/bookings` uses SESSION_INITIATED, SESSION_IN_PROGRESS and SESSION_COMPLETED for ONLINE rows and can save the meeting link with `PUT /api/booking-details/{id}`. Local Chrome placed an ONLINE customer booking with no address, saved a meeting link on `/bookings`, and showed that link to the customer only after confirmation. A follow-up pass used staff New Booking for an ONLINE Pay now walk-in and a prepaid subscription ONLINE visit. A later pass booked a prepaid ONLINE visit from the customer Subscriptions tab. [Testing](TESTING.md#online-remote-booking)

### Customer home delivery

GET `/api/customer-app/shop` returns linked stores plus other active DELIVERY stores, with offer `pickup`, `delivery`, `linked`, `deliveryFee` and `deliveryAreas` flags. POST `/api/customer-app/delivery` and POST `/api/customer-app/delivery/cart` require `order.create`, reserve stock and write a cash HOME_DELIVERY order. CustomerShop and SellerCart collect the address and call those endpoints. `POST /api/customer-app/delivery/cart` also accepts `couponCode`, and each seller includes `linked`. Staff manage these orders with `DeliveryPanel` on `/orders` and `/deliveries`. Local Chrome used CustomerShop delivery, Orders cash receipt and Complete to DELIVERED. A follow-up pass used SellerCart Checkout for delivery and unlinked LBNagar Order for delivery. [Testing](TESTING.md#customer-home-delivery)

### Lifecycle and payment statuses

Order reads return canonical lifecycle names such as ORDER_ACCEPTED, READY_FOR_PICKUP, PICKUP_COMPLETED, COMPLETED and DELIVERED. Payment reads return PAYMENT_PENDING, PAYMENT_COMPLETED, PAYMENT_FAILED and PAYMENT_REFUNDED independently of the order or booking lifecycle. Booking reads return BOOKING_PLACED through BOOKING_CLOSED, with home visits using STAFF_ASSIGNED, STAFF_DISPATCHED and STAFF_ARRIVED. `/orders`, POS Orders and `/bookings` display those names. V57 remaps stored CREATED, BLOCKED, PAID, PENDING and older booking names. `POST /api/orders/{id}/status?status=` and `POST /api/booking-details/{id}/status?status=` accept the canonical names and legacy aliases. Backend `LifecycleStatuses` and `PaymentStatuses` and dashboard `src/common/lifecycleStatus.ts` hold the mappings. [Testing](TESTING.md#lifecycle-and-payment-statuses)

### Walk-in pay-at-booking

`POST /api/booking-details` accepts `payAtBooking`. For a walk-in, `BookingCompletionInvoiceService.collectAtBooking` places and pays a cash service order. Completion finishes that order and generates the invoice. Staff cancellation or deletion before invoicing calls `refundPrepaid`. The booking cash, completion, invoice and refund paths accept booking permissions alongside the POS permissions. [Testing](TESTING.md#walk-in-pay-at-booking)

### Dashboard audit view

`/audit-events` calls `GET /api/audit-events?limit=` under `user.read`. The default limit is 50. [Testing](TESTING.md#dashboard-audit-view)

### Business capabilities

[Business capabilities](CAPABILITIES.md) maps /api/capabilities and /api/me/context to /capabilities, DashboardShell, navigation, POS, seller alerts and dashboard shortcuts. See the linked API and V56 setting reference.

### Seller Web Push

SellerAlerts mounts SellerPushControl. Authenticated /api/me/seller-push GET returns the VAPID public key, POST binds the current seller workspace, GET and DELETE /{id} are owner scoped. The worker in public/seller-push.js shows minimal alerts and links to orders or bookings. V54 adds seller_push_device and seller_push_delivery with transactional triggers for orders, payment status and booking changes. SellerPushWorker rechecks access before WebPushSender sends encrypted payloads.

### Seller alerts and subscription visits

ShellHeader mounts SellerAlerts for resolved businesses with accessible active stores and order.read or booking.read. Booking alerts stay hidden when `/bookings` is in disabledPaths. The bell reads GET `/api/me/seller-notifications` every 10 seconds while visible and on focus. The API returns the latest 30 uncleared rows for the active business, workspace stores and active store. Opening the panel POSTs READ for unread ids. Clear all POSTs CLEARED. Initial load is silent. New ids toast and dispatch seller:orders or seller:bookings so the lists refresh. History survives reload. V55 stores seller_notification and per-user seller_notification_state.

### Responsive marketplace

CustomerAppPage and CustomerShop retain existing customer-app endpoints. The dashboard filters and sorts locally and counts a grouped item once per category. No API or schema change.

### [Customer marketplace](TESTING.md#customer-marketplace)

CustomerAppController GET /api/customer-app/shop returns linked sellers with aggregate ratings, signed-in user ratings, offers and own orders with store IDs. PUT /api/customer-app/sellers/{storeId}/rating requires customer.preferences, active link and completed purchase. V53__customer_seller_rating.sql keeps one rating per store and user. POST /api/customer-app/pickup/cart requires order.create. CustomerPickupService validates one store, 1–100 distinct lines, quantities 1–99, currency and price in one transaction. Service scheduling uses the existing booking endpoint.

### Orders list filters

OrderManagementPage.tsx loads the existing store or scoped order list, then filters locally by date preset or custom range and by status tab. Tabs use the canonical lifecycle names from `orderStatus`, and legacy names are normalized before matching. The list sorts by orderDate, then id, latest first. No new API.

### [Paid pickup refund](TESTING.md#paid-pickup-refund)

OrderManagementPage.tsx uses orderService.refundPickup to POST /api/orders/{id}/pickup-cash-refund. OrderController and OrderServiceImpl require order.refund and store access. V52 stores immutable customer_pickup and cash_refunded_minor, cash_refunded_at and cash_refunded_by on orders. Only new customer checkouts set the flag. Legacy editable notes cannot authorize refunds.

## Customer dashboard

BookingDetailsDTO returns appointmentDay as a calendar date. Customer history and rescheduling use this field before falling back to appointmentDate.

Under /api/customer-app, GET /shop returns offers and purchase summaries (order.read). PUT /wishlist?save=true or false takes storeId, kind and id (customer.preferences). POST /pickup takes storeId, productId (offering), quantity, unitPrice and currency (order.create). POST /bookings accepts storeId and one serviceIds entry for ordinary visits or a subscription seat for existing plans. The server derives customer identity.

`GET /api/customer-app/home`, `/slots` and `/employees` require `booking.read`. `POST /bookings`, `POST /bookings/{id}/cancel` and `PUT /bookings/{id}/reschedule` require `booking.create`. V48 links `customers.user_id` and `customer_subscription_seat.user_id` and adds store `customer_may_choose_employee` and `customer_cancel_hours`. `POST /api/store-subscriptions/{id}/seats/{seatId}/login` creates a seat login. `GET` and `PUT /api/store-subscriptions/store/{storeId}/customer-settings` read and save those store settings from `/subscriptions`. The store form also edits them.

Edit Product sends optional price to PUT /api/store-product/{productId}. Backend checks pricing.create or pricing.update alongside store_product.update. Omission keeps existing prices.

PUT /api/business-service/{id} persists supplied duration in minutes and preserves it on omission.

CatalogIssueIcon uses existing list responses only on /store-offered-products, /store-offered-services and /packages. Missing package prices stay unset on read. No API changes.

[Mixed currency reports](TESTING.md#mixed-currency-reports) use saved order and invoice currencyCode. Product order lines carry currencyCode. Lot sales expose totalsByCurrency and a null legacy total for mixed results.

[Store revenue by currency](TESTING.md#store-revenue-by-currency) uses GET /api/stores/{storeId}/metrics. Each of todayByCurrency, lastSevenDaysByCurrency and monthByCurrency groups totals and counts by saved currency for settled sales (`COMPLETED`, `PICKUP_COMPLETED`, `DELIVERED`). Legacy scalar revenue fields cover only the current currency.

## Store currency

Add and Edit Store use a native select with autocomplete off. Options come from GET /api/stores/countries (store.read). Store writes accept countryCode and omitted updates preserve the previous value. Store responses and activeStoreOptions supply currencyCode. V50 adds store.country_code and historical orders.currency_code and invoice.currency_code. The server resolves new order currency from the store and copies it to invoices. Payment initiation checks the saved currency.

## Store subscriptions

`GET /api/store-subscriptions/packages/store/{storeId}` lists store subscription packages under `subscription.read`. `POST` and `PUT /api/store-subscriptions/packages` save seats, included store services, unlimited or visit quota, term prices and terms text under `subscription.manage`. `POST /api/store-subscriptions/sell` places a cash order as item type 5, records cash, completes the order, generates an invoice, and opens the sold subscription under `subscription.create`. `POST /api/store-subscriptions/{id}/renew` sells the next term from the day after the current end date. `POST /api/store-subscriptions/{id}/seats` adds a seat customer. `/subscriptions` has Subscription Packages, Sell Subscription and Active Subscriptions. New subscription package offers Monthly Care, Unlimited Care, Family Care and Flexible Package, then opens the editable form. The package list and Sell Subscription show those packages so one can be picked directly. `/bookings` can send optional `subscriptionSeatId` with `POST /api/booking-details`. Booking create reserves a visit. Cancel or delete restores it. Complete or no-show consumes a limited visit. HOME visits use the same quota rules when the store service supports home. [Testing](TESTING.md#staff-home-visits)

## Store packages

`GET /api/store-offered-packages/store/{storeId}` and `GET /api/store-offered-packages/{id}` return package items with quantity, live selling price, MRP, purchase cost and discount percent, plus suggested price, totals, expiry, catalog flags and any price-review notice. Product purchase cost follows the FEFO lot. Service purchase cost is the catalog `minCost`. `POST` and `PUT` accept `items` with `itemType`, `itemId` and `quantity`, plus `showAsProduct`, `showAsService` and `showAsPackage`. `/packages` waits for a search, then populates matching store products and services by store alias and business catalog name and lets the user multi-select those matches. Store Offered Products lists packages with `showAsProduct`. Store Offered Services lists packages with `showAsService`. POS lists active packages with `showAsPackage` and checks out package lines as item type 4. Place-order writes `packageContents` on the order item from the current package lines. Order and invoice reads return those contents, and the order and invoice screens list each included product or service with its quantity. Catalog service create and update accept `minCost`, `mrp` and selling `amount`. [Testing](TESTING.md#order-and-invoice-package-contents)

## GST compliance

`GET/PUT /api/gst/platform` reads and saves operator GSTIN, consideration collection and TCS settings. `GET/PUT /api/gst/business/{businessId}` reads and saves seller GSTIN, taxpayer type, state, enrolment and PAN, and an optional store state. The dashboard `/gst-settings` page is limited to system admin. The business page GST tab saves seller configuration. Product and service forms submit HSN/SAC and tax classification. Checkout preview and order placement apply seller rules before GST calculation. The invoice tab shows seller GSTIN, place of supply, document kind, TCS, settlement and line HSN/SAC. [Testing](TESTING.md#gst-compliance-flow)

## Workspace header

GET /api/me/context supplies workspaceBusinesses and activeStoreOptions as ordered id and name pairs. MeContextController restricts businesses to accessible IDs for employees. Store options require a selected active business, active stores and workspace access. Store names require store.read or unrestricted access. AuthProvider resolves a sole store on business selection. WorkspaceSwitcher consumes these options without a paginated store lookup. Accessible and inactive ID lists remain available to other consumers.

## Employee list assignment filters

Account disabling is separate from employee membership status. `PUT /api/users/{id}` revokes access and refresh tokens when enabled or the account email changes. Authenticated requests and refreshes check current account status and the persisted session version. The existing administrator revocation endpoint, logout, and password reset or change revoke both token types. Profile and account-status edits preserve verification, lock and expiry flags. [Account revocation evidence](TESTING.md#immediate-account-and-session-revocation)

The backend resolves membership scope on every authenticated request. While visible, the dashboard automatically checks context every ten seconds and also refreshes on window focus, visibility restoration and access denial. If the active scope is revoked, the client queries the authenticated unscoped context, resolves an accessible replacement workspace and applies the validated result. Changes in scope and grants cause the route contents to reload. [Active session evidence](TESTING.md#active-session-permission-and-workspace-synchronization)

The dashboard uses resolved business membership scope to render a no-active-membership state for unassigned employees. The state exposes personal Profile and context refresh without tenant metrics. Standalone Customer and Guest roles retain their account workflows. Overview metric requests require the corresponding read permission, and the workspace switcher fetches store names only when the resolved store scope and read permission allow it.

Store Managers and Cashiers require at least one explicit store. The store-assignment endpoint reports the requirement for existing roles. The form combines this with the pending role selection to disable Business-wide and validate an empty selection. Employee and Membership writes validate the resulting roles and store set, including role-only updates.

GET /api/employees exposes role IDs, store assignment IDs filtered to the caller's effective stores, and a business-wide indicator. The page uses these fields for role and store filters. A store filter includes business-wide employees from its owning business. Clear filters restores the current API-scoped employee list. [Testing](TESTING.md)

Employee rows show the role and store assignments returned for the workspace. For employees staying in the same business, the edit form loads `GET /api/employees/{id}/store-assignment` for the caller's manageable stores, current assignments, and scope controls. The form saves changes with the profile in `PUT /api/employees/{id}`. A populated `storeIds` set assigns the selected stores, an empty set chooses business-wide scope, and omission preserves the assignment. Eligibility for business-wide store access continues to follow the employee's role. The legacy single-store field remains available for creation and business transfers. The Membership update endpoint also accepts full assignment sets. [Employees page](../../clapp-dashboard/src/features/employeeManagement/pages/EmployeeManagementPage.tsx) · [Store assignment field](../../clapp-dashboard/src/features/employeeManagement/components/EmployeeStoreAssignmentField.tsx) · [Employee service](../../ClappN/src/main/java/biz/craftline/server/feature/employeemanagement/domain/service/EmployeeService.java)

## Manual checkout discounts

POS passes optional manualDiscountType/manualDiscountValue on each line and manualBillDiscountType/manualBillDiscountValue for the cart through /api/promotions/preview and /api/orders/new. Both validate the dedicated order.discount grant in the owning business and use ManualCheckoutDiscounts for promotional and manual allocation and rounding. Checkout persists the combined accepted amounts, and the invoice snapshots those amounts and computed tax. Promotion redemption accounting retains the eligible promotion contributions separately. [Manual pricing](../../ClappN/src/main/java/biz/craftline/server/feature/ordermanagement/application/service/ManualCheckoutDiscounts.java) · [Testing](TESTING.md)


## Mixed-order invoice snapshots

Invoice generation snapshots item type and item name alongside the existing offering ID, amount and GST fields. V28 columns are nullable for older invoices. The PDF labels new rows by type and ID, even when product and service offering IDs overlap. The invoice tab renders saved discounts and included/extra GST; both mixed scenarios were reconciled across preview, order, receipt and invoice. [Migration](../../ClappN/src/main/resources/db/migration/V28__invoice_item_identity.sql) · [Testing](TESTING.md)


## POS · Catalog GST defaults

Manage Products and Manage Services submit optional gstDefaults (gstMode, gstPercentage, cgstPercentage, sgstPercentage) on their existing create and update endpoints. The backend validates and persists the configuration, preserves stored defaults on omitted updates and clears rates for explicit NONE. Scoped store catalog lists expose the inherited GST configuration even when a selling price comes from a lot or store-specific service price. The POS cart initializes a new line with these values, retains edits when its quantity changes, and submits the selected treatment to the existing promotion preview and checkout. Invoice data snapshots the calculated checkout tax. [GST fields](../../clapp-dashboard/src/common/components/GstDefaultsFields.tsx) · [POS page](../../clapp-dashboard/src/features/pos/pages/POSPage_refactored.tsx) · [GST defaults](../../ClappN/src/main/java/biz/craftline/server/feature/businesstype/domain/model/GstDefaults.java) · [V27](../../ClappN/src/main/resources/db/migration/V27__catalog_gst_defaults.sql)

## POS-001 · Place a scoped order

From the authorized `/pos` page, the payment modal sends `POST /api/orders/new` with store, items, amounts and payment info in the order DTO. Axios attaches the bearer token and selected scope headers. The backend requires `order.create`, validates the submitted store and prices, saves order and item rows, reserves physical stock and returns `APIResponse<OrderDTO>` with the order in BLOCKED state. The POS clears the placed cart and refreshes orders and inventory after placement. The saved order remains available for cash receipt. Verification pending across the live HTTP and database boundary. [POS page](../../clapp-dashboard/src/features/pos/pages/POSPage_refactored.tsx) · [Payment modal](../../clapp-dashboard/src/features/pos/components/AdvancedPOSPaymentModal.tsx) · [Order controller](../../ClappN/src/main/java/biz/craftline/server/feature/ordermanagement/api/controller/OrderController.java) · [Order service](../../ClappN/src/main/java/biz/craftline/server/feature/ordermanagement/application/service/OrderServiceImpl.java)

## POS-002 · Resolve discount differences

The payment modal can call `POST /api/promotions/preview` with store, coupon and priced lines. It requires `coupon.read` and returns a preview DTO. Actual placement recomputes prices and eligibility. A structured HTTP 409 can open the discount dialog and retry order placement with `discountResolution`. The preview shows the projected payable. The receipt step uses the saved order amount. Verify mismatch, confirmation and persistence together. [Payment modal](../../clapp-dashboard/src/features/pos/components/AdvancedPOSPaymentModal.tsx) · [Promotion controller](../../ClappN/src/main/java/biz/craftline/server/feature/couponmanagement/api/controller/PromotionController.java) · [Order service](../../ClappN/src/main/java/biz/craftline/server/feature/ordermanagement/application/service/OrderServiceImpl.java)

## POS-003 · Settle tender and show payment status

The active modal submits pending cash, Razorpay or Stripe tender. The server returns a BLOCKED order with the saved payable. Cash uses `POST /api/orders/{id}/cash-receipt` with `amountReceivedMinor`. Gateway checkout calls `POST /api/payments/initiate`, then `POST /api/payments/razorpay/verify` or `POST /api/payments/stripe/session`. Those settlement endpoints require `payment.create`, store access and provider evidence before marking the order paid. Stripe returns through `/payment/callback`. Signed provider webhooks can also update payment status. The Orders tab can reopen an eligible pending cash or gateway order for the current store. The backend exposes scoped transaction reads through `GET /api/payments/order/{orderId}` with `payment.read`, returning a list. Order detail instead requests an unimplemented `/api/payment-info/order/{id}` contract. [Payment modal](../../clapp-dashboard/src/features/pos/components/AdvancedPOSPaymentModal.tsx) · [POS endpoints](../../clapp-dashboard/src/features/pos/api-endpoints.ts) · [Payment controller](../../ClappN/src/main/java/biz/craftline/server/feature/paymentmanagement/api/controller/PaymentController.java) · [Webhook controller](../../ClappN/src/main/java/biz/craftline/server/feature/paymentmanagement/api/controller/WebhookController.java)

## POS-004 · Complete, cancel or refund

`POST /api/orders/{id}/complete` checks the stored order and store. Cash and gateway orders need a matching recorded payment and target-business `order.complete` or `order.update`. Completion converts reservations to sales. Cancellation retains `order.update`, releases reservations and rejects paid cash or gateway orders. The separate `POST /api/payments/{providerPaymentId}/refund` requires `payment.refund` and checks the linked order's scope. The order detail dialog describes stock release and keeps cash reversal out of the cancellation action. The refund handler requires a provider identifier from the payment lookup in POS-003. [Order list](../../clapp-dashboard/src/features/orders/pages/OrderManagementPage.tsx) · [Order detail](../../clapp-dashboard/src/features/pos/pages/OrderDetailsPage.tsx) · [Order service](../../ClappN/src/main/java/biz/craftline/server/feature/ordermanagement/application/service/OrderServiceImpl.java) · [Payment controller](../../ClappN/src/main/java/biz/craftline/server/feature/paymentmanagement/api/controller/PaymentController.java)

## POS-005 · Generate and view an invoice

Order detail and `/invoices` send order and store IDs to `POST /api/invoices/generate`, requiring `invoice.create`. The backend checks order/store ownership and target-business authority. It returns an existing active invoice or creates one only after completion and full recorded payment. `GET /api/invoices/order/{id}` and `GET /api/invoices/{id}/pdf` require `invoice.read`. Order detail renders the returned invoice immediately using the saved total and actual invoice fields. Both active download actions use the shared client with PDF response handling and token refresh. [Order detail](../../clapp-dashboard/src/features/pos/pages/OrderDetailsPage.tsx) · [Invoice management](../../clapp-dashboard/src/features/invoices/pages/InvoiceManagementPage.tsx) · [Invoice controller](../../ClappN/src/main/java/biz/craftline/server/feature/invoicemanagement/api/controller/InvoiceController.java) · [Invoice service](../../ClappN/src/main/java/biz/craftline/server/feature/invoicemanagement/application/service/InvoiceServiceImpl.java)

## ONB-001 · Create a business and provision its owner

`/businesses` checks `business.read` and mounts the business list and owner form. It sends `POST /api/business` with business and owner fields and gets `APIResponse<BusinessDTO>`. The backend authenticates the creator, validates its create request and matches or provisions the owner by email. The transactional service saves the business and grants the owner role through the business membership created by the employee service. The UI refetches its visible businesses and closes the form. If the initiating user differs from the owner, the new business may remain outside that user's list scope. Verify this handoff and effective create authorization. [Business list](../../clapp-dashboard/src/features/business/pages/BusinessListPage.tsx) · [Business client](../../clapp-dashboard/src/features/business/services/businessService.ts) · [Business controller](../../ClappN/src/main/java/biz/craftline/server/feature/businessstore/api/controller/BusinessEntityController.java) · [Business service](../../ClappN/src/main/java/biz/craftline/server/feature/businessstore/application/service/BusinessEntityServiceImpl.java)

## ONB-002 · Create a store under the business

`/stores` and its page check `store.read`. The form requires a store name and selected business, and calls `POST /api/stores` with `AddNewStoreRequest` fields. The backend requires an existing owning business and `store.create` in that business, writes the store and returns 201 with `APIResponse<StoreDTO>`. Updates and deletion check permission in the stored business. Ordinary edits preserve the owner. The UI refetches the list and closes the modal after success. Verify denied or unresolved business IDs, result visibility and store linkage on subsequent edits. [Store page](../../clapp-dashboard/src/features/store/pages/StoreListPage.tsx) · [Store client](../../clapp-dashboard/src/features/store/services/storeService.ts) · [Store controller](../../ClappN/src/main/java/biz/craftline/server/feature/businessstore/api/controller/StoreController.java) · [Store service](../../ClappN/src/main/java/biz/craftline/server/feature/businessstore/application/service/StoreServiceImpl.java)

## ONB-003 · Assign an employee and record lifecycle

The active employee page additionally checks `user.read`. The modal loads businesses, stores for the business, and roles through `/api/roles`, which requires `user.permissions`. It sends `EmployeeRequest` fields to `POST /api/employees` under `user.create`. For new accounts, the controller checks destination scope and delegation before provisioning, saves the account and membership/profile in one transaction, and sends the invite after commit. Updates, activation and deactivation require target-business `user.update`, and employee transfers check both businesses. Soft deletion requires target-business `user.delete`. History uses `user.read`. The page displays action feedback and reloads the employee list. Verify delegation, ownership, consistency on failure and history for the resulting assignment. [Employee page](../../clapp-dashboard/src/features/employeeManagement/pages/EmployeeManagementPage.tsx) · [Employee form](../../clapp-dashboard/src/features/userManagement/components/EmployeeModal.tsx) · [Employee controller](../../ClappN/src/main/java/biz/craftline/server/feature/employeemanagement/api/controller/EmployeeController.java) · [Employee service](../../ClappN/src/main/java/biz/craftline/server/feature/employeemanagement/domain/service/EmployeeService.java) · [Role controller](../../ClappN/src/main/java/biz/craftline/server/feature/usermanagement/api/controller/RoleController.java)

## ONB-004 · Enter the assigned workspace

Login and `GET /api/me/context` return identity and scope data to the dashboard. Backend scope resolution reads active memberships and their assigned roles/stores. The switcher stores business and store selections and the HTTP client appends scope headers to later requests. The selection handlers update local state without a context refresh. Verify that owner/employee login exposes only the intended assignments and that switches preserve a valid pair and reload access-sensitive data. [Auth provider](../../clapp-dashboard/src/features/auth/AuthProvider.tsx) · [Switcher](../../clapp-dashboard/src/features/auth/components/WorkspaceSwitcher.tsx) · [HTTP client](../../clapp-dashboard/src/common/utils/axiosHttpClient.ts) · [Scope resolver](../../ClappN/src/main/java/biz/craftline/server/config/security/UserScopeResolver.java)

## CAT-001 · Maintain the business catalog

`/manage-products` and `/manage-services` map form data to product/service DTOs and call `/api/business-product` and `/api/business-service`. Controllers use `product.*` and `service.*`. Catalog services enforce ownership and name rules, then save master entities whose nullable business IDs distinguish templates. Create and update accept `businessTypeIds` and `brandIds`. Responses include `businessTypes` and `brands`. Primary business types and product brands remain available. V49 adds `business_service_brands`. Omitting service brand IDs preserves assignments and sending an empty list clears them. V37 stores extra assignments in `business_product_business_types`, `business_product_brands` and `business_service_business_types`. Categories were already many-to-many. UI lists and client-side filters consume the response lists and fall back to the primary assignment. Filters match any selected value within a dimension and require every active dimension. On entry, both screens read assigned stores from `GET /api/stores/list` or `GET /api/stores/list/{businessId}` under `store.read` and preselect every distinct store business type. The service client business-specific list uses a different path from the backend `/listByBusiness/{id}` and declares deletion where the controller has no DELETE. Category and brand data feed the catalog forms. Create and update also accept optional `mrp`. Updates that omit MRP keep the stored value. Catalog lists show selling price, MRP and a discount percent. [Product page](../../clapp-dashboard/src/features/products/pages/ProductManagementPage.tsx) · [Service client](../../clapp-dashboard/src/features/services/services/serviceService.ts) · [Product controller](../../ClappN/src/main/java/biz/craftline/server/feature/businesstype/api/controller/BusinessProductController.java) · [Service controller](../../ClappN/src/main/java/biz/craftline/server/feature/businesstype/api/controller/BusinessServiceController.java) · [V37](../../ClappN/src/main/resources/db/migration/V37__catalog_multi_business_types_and_brands.sql) · [V38](../../ClappN/src/main/resources/db/migration/V38__catalog_and_lot_mrp.sql) · [Assigned-store defaults](../../clapp-dashboard/src/features/products/hooks/useAssignedStoreBusinessTypeIds.ts) · [Store client](../../clapp-dashboard/src/features/store/services/storeService.ts)

## CAT-002 · Offer a catalog item at a store

The offering editors select a store and submit a product/service offering DTO to `POST /api/store-product/save` or `POST /api/store-service/save` under `store_product.create` or `store_service.create`. The Add Store Service dialog also collects minimum cost, selling price and MRP. After the offering is saved, the dashboard writes the store selling price through `/store/service/price/add` and updates catalog `minCost` and `mrp` through `/api/business-service/{id}` when those values change. The services resolve master catalog and target store, check compatibility and ownership, and persist a store offering. Store-filtered reads provide the item lists for POS. Offering reads also return `mrp` and `minCost`. Product offerings use the priced FEFO lot MRP when that lot has one, otherwise the catalog MRP. Service offerings copy the master MRP and minimum cost. Transactional bulk `/assign` contracts exist separately. No active bulk flow was traced in the standalone offering pages. [Product offering editor](../../clapp-dashboard/src/features/storeOfferedProduct/pages/StoreOfferedProductPage.tsx) · [Service offering editor](../../clapp-dashboard/src/features/storeOfferedService/pages/StoreOfferedServicePage.tsx) · [Product offering backend](../../ClappN/src/main/java/biz/craftline/server/feature/businessstore/application/service/ProductsOfferedByStoreServiceImpl.java) · [Service offering backend](../../ClappN/src/main/java/biz/craftline/server/feature/businessstore/application/service/ServicesOfferedByStoreServiceImpl.java)

Product Details seller uses `GET /api/stores/{storeId}` (`store.read`), product order history uses `GET /api/store-product/{productId}/orders` (`order.read` and `store_product.read`), and reviews use `GET /api/store-product/{productId}/reviews` (`store_product.read`). The two new endpoints verify the offering tenant and selected workspace. Order lines use saved lot allocations, with the checkout resolver for unallocated legacy lines. V25 stores review display names, ratings, comments and timestamps under the offering ID. [Read controller](../../ClappN/src/main/java/biz/craftline/server/feature/businessstore/api/controller/ProductDetailReadController.java)

## CAT-003 · Price and stock a store offering

`/manage-lots` selects a store offering and sends a lot request with store, product and quantity to `POST /api/product-lots` under `inventory.create`. The service verifies store scope and saves the lot and aggregate addition in a transaction. On creation, callers with inventory.create and pricing.create can supply an optional sellingPrice, saved in the same transaction under the new lot ID. The unitPrice field represents the purchase cost. Lot create and update also accept optional `mrp`. Updates that omit MRP keep the stored value. The store inventory client reads `GET /api/store-inventory/{storeId}` under `inventory.read`. Store Offered Products uses that inventory read to show total, blocked, sold and remaining for each offering. Manage Lots and Product Details compute remaining as total minus blocked minus sold. Pricing endpoints under `/store/lot` and `/store/service` use `pricing.*` permissions and persist price history. Manage Lots loads every lot for the selected store from `GET /api/product-lots?storeId=` under `inventory.read`, including inactive lots, and groups them by product. Product Details still loads one offering from `GET /api/product-lots/product/{offeringId}`. Manage Lots uses the lot selling-price controls. Manage Lots and Product Details hide the purchase-cost amount and open it from an info icon. Add Lot derives entire lot price from quantity times purchase cost, or purchase cost from entire lot price divided by quantity, then still saves unit purchase cost. `GET /api/product-lots/{lotId}/sales` under `inventory.read` returns completed-sale quantity grouped by order-item selling price, with line amounts and a total. Lot rows show that received total and open the quantity-by-price history in a dialog. Store Offered Products and Product Details read product history from `GET /api/store-product/product-price-list/{productId}` under `pricing.read`. Store Offered Services change selling price through `/store/service/price/add` and `/store/service/price/update`, read history from `GET /store/service/{serviceId}/prices`, and change MRP by updating the catalog service under `service.update`. Service price writes now persist `itemType` 1. POS joins offering rows with inventory using offering IDs, displays the supplied price, and sends the item ID to order creation. The order service resolves prices and uses the submitted item ID for lot reservation. Verify the same identity across master, offering, price and lot lookups. [Lot page](../../clapp-dashboard/src/features/lots/pages/LotManagementPage.tsx) · [POS page](../../clapp-dashboard/src/features/pos/pages/POSPage_refactored.tsx) · [Lot service](../../ClappN/src/main/java/biz/craftline/server/feature/inventorymanagement/application/service/ProductLotServiceImpl.java) · [Price service](../../ClappN/src/main/java/biz/craftline/server/feature/businessstore/application/service/StoreItemPriceServiceImpl.java) · [Order price resolver](../../ClappN/src/main/java/biz/craftline/server/feature/ordermanagement/application/service/OrderCatalogPriceResolver.java)

## CAT-004 · Create and activate a promotion

`/promotions` lists by active store or business using `/api/promotions` and sends a promotion DTO with workspace IDs on create. List requires `coupon.read`, create requires `coupon.create`, and activate/pause require `coupon.update`. The service validates the promotion, checks scope and saves the definition and status. The live screen refetches its list, while the store detail promotions tab uses mock data. The POS preview and authoritative order evaluation are traced in POS-002. [Promotion page](../../clapp-dashboard/src/features/promotions/pages/PromotionManagementPage.tsx) · [Store tab](../../clapp-dashboard/src/components/store/tabs/StorePromotions.tsx) · [Promotion controller](../../ClappN/src/main/java/biz/craftline/server/feature/couponmanagement/api/controller/PromotionController.java) · [Discount trace](API_UI_MAPPING.md#pos-002--resolve-discount-differences)

## CUS-001 · Register and maintain a scoped customer

`/customers` uses the scoped store list or general list, both requiring `customer.read`. Create and update send `CustomerDTO` to `POST /api/customers` and `PUT /api/customers/{id}` under `customer.create/update`. The service requires business or store scope and maps the DTO to persisted customer data. The UI refetches on success and closes its form. It initializes a store ID but does not supply a business ID for business-only creation. The loyalty adjustment endpoint exists separately, with no traced page action and an authorization gap for business-only records. [Customer page](../../clapp-dashboard/src/features/customers/pages/CustomerManagementPage.tsx) · [Customer controller](../../ClappN/src/main/java/biz/craftline/server/feature/customermanagement/api/controller/CustomerController.java) · [Customer service](../../ClappN/src/main/java/biz/craftline/server/feature/customermanagement/application/service/CustomerServiceImpl.java)

## CUS-002 · Maintain a linked address

`/api/addresses` exposes permission-gated list, lookup, search and CRUD with address request/response models. The backend resolves scope through owner type and reference ID. Customer and booking screens submit inline address text through their own APIs. The generic client declares type/reference lookup and CRUD, but no active call from either page was found. Service update validates the new owner when both ownership fields are supplied. Determine the intended canonical address and require validation of the combined owner pair after edits. [Address client](../../clapp-dashboard/src/features/addresses/services/addressService.ts) · [Address controller](../../ClappN/src/main/java/biz/craftline/server/feature/addressmanagement/api/controller/AddressController.java) · [Address service](../../ClappN/src/main/java/biz/craftline/server/feature/addressmanagement/domain/service/AddressService.java)

## BKG-001 · Create and manage a service appointment

`/bookings` loads by active store or general scope with `booking.read`. Booking reads return `customerName`, `serviceName` and `staffName`. The list and expanded row show those names. The form fills the active store by name, searches customers with `GET /api/customers/store/{storeId}/search`, can create a missing customer, searches store staff, and lists the selected customer's active subscriptions and subscribed services as checkboxes. Remaining visits subtract reserved bookings. A rejected create stays on the form and shows the backend message. It then submits a booking DTO containing customer/service/staff/store IDs, `serviceIds`, date/time, duration, location, optional `subscriptionSeatId` and optional `payAtBooking` to `POST /api/booking-details` with `booking.create`. The backend checks submitted store access, saves the entity and writes `booking_service` rows. A walk-in with `payAtBooking` places a cash service order and records cash immediately. Status and delete use `booking.update` and `booking.delete`. Completing a booking stores `invoiceId`. A subscription visit reuses the subscription sale invoice. A walk-in visit that was not prepaid places a cash service order for every selected service, records cash, completes it and generates an invoice. A prepaid walk-in completes and invoices the same order. Cancel or delete of a paid unfinished walk-in refunds that cash. Booking cash, completion, invoice and prepaid refund accept `booking.update`. The unpaid prepaid row shows Paid at booking. The completed row shows the invoice and can download the PDF with `invoice.read`. UI refetches successful changes. Catalog and store service writes accept `visitLocation` STORE, HOME, BOTH or ONLINE. `/manage-services` and `/store-offered-services` show that flag. ONLINE bookings need no address. `/home-visits` lists bookings with location HOME and defaults New Booking to At Home. Booking create rejects HOME unless every selected store service supports home, and it requires an address and customer phone. It also rejects an assigned employee whose PENDING, CONFIRMED or IN_PROGRESS booking overlaps the requested slot by duration. The service exposes general update and date-range queries, but the traced management page does not offer a rescheduling flow. Status transition enforcement was not added in this phase. [Booking page](../../clapp-dashboard/src/features/bookings/pages/BookingManagementPage.tsx) · [Booking controller](../../ClappN/src/main/java/biz/craftline/server/feature/ordermanagement/api/controller/BookingDetailsController.java) · [Booking service](../../ClappN/src/main/java/biz/craftline/server/feature/ordermanagement/application/service/BookingDetailsServiceImpl.java)

## BKG-002 · Associate a booking with an order

`POST /api/orders/new` accepts nested booking details in an order item DTO under `order.create`. The order service validates store access. The entity relationship can cascade persistence to booking details. The nested DTO mapper does not copy the store/customer/service/order-item references, and the active POS order builder does not send nested booking details. Standalone bookings carry a scalar order-item ID. A walk-in paid at booking creates the cash service order immediately and stores the first order item. Completing that booking finishes the same order. Completing an unpaid walk-in creates the cash service order then. Completing a subscription visit leaves the prepaid subscription order in place. No active dashboard action was traced to reconcile nested POS booking details. [POS payment modal](../../clapp-dashboard/src/features/pos/components/AdvancedPOSPaymentModal.tsx) · [Order DTO mapper](../../ClappN/src/main/java/biz/craftline/server/feature/ordermanagement/api/mapper/OrderDTOMapper.java) · [Order item entity](../../ClappN/src/main/java/biz/craftline/server/feature/ordermanagement/infra/entity/OrderItemEntity.java) · [Booking entity](../../ClappN/src/main/java/biz/craftline/server/feature/ordermanagement/infra/entity/BookingDetailsEntity.java)

## IAM-001 · Maintain scoped user accounts

`/user-management` loads `GET /api/users` under `user.read`. The backend filters users by applicable scope and returns user DTOs. Deletion uses `DELETE /api/users/{id}` with `user.delete` and target visibility checks. The status toggle sends a string `status` through `PUT /api/users/{id}`. The backend requires `user.update` and binds an update DTO with a primitive boolean `enabled` field and no status field. Confirm actual update binding before treating either toggle direction as supported. [User management page](../../clapp-dashboard/src/features/userManagement/pages/UserManagementPage.tsx) · [User controller](../../ClappN/src/main/java/biz/craftline/server/feature/usermanagement/api/controller/UserController.java) · [Update DTO](../../ClappN/src/main/java/biz/craftline/server/feature/usermanagement/api/dto/UserUpdateRequest.java)

## IAM-002 · Edit shared role permissions

`/privileges` loads role and permission catalogs and gets role permissions using `GET /api/roles/{roleId}/permissions`. Adds and removals send permission ID lists to the role permission endpoints. The backend requires `user.permissions` and mutates the shared role definition. The UI reloads role permission data. Confirm persistence and its effects on all intended account and membership contexts. [Privileges page](../../clapp-dashboard/src/features/userManagement/pages/PrivilegesPage.tsx) · [Role controller](../../ClappN/src/main/java/biz/craftline/server/feature/usermanagement/api/controller/RoleController.java) · [Role service](../../ClappN/src/main/java/biz/craftline/server/feature/usermanagement/domain/service/RoleService.java)

## IAM-003 · Assign user roles and individual permissions

`/user-role-permissions` reads user, role and permission data. Save sends `role` and `permissions` through the general update endpoint and locally reports success. Neither field is in `UserUpdateRequest`. The backend's separate `POST /api/users/{userId}/roles/{roleId}` requires `user.permissions` and applies an account role after a visibility check. No active per-user override write endpoint was identified. Clarify global and membership role delegation and how individually granted or denied permissions should be managed. [Role editor](../../clapp-dashboard/src/features/userManagement/pages/UserRolePermissionsPage.tsx) · [User controller](../../ClappN/src/main/java/biz/craftline/server/feature/usermanagement/api/controller/UserController.java) · [Update DTO](../../ClappN/src/main/java/biz/craftline/server/feature/usermanagement/api/dto/UserUpdateRequest.java)

## IAM-004 · Change or recover credentials and end sessions

`/profile` validates credential fields and calls `POST /api/auth/change-password`; the backend resolves the current account and revokes refresh tokens after the password change. The profile invokes logout after success. Administrative employee reset initiation calls `/api/auth/forgot-password`. The backend supports reset completion through `/api/auth/reset-password` and the client declares that call, but the active shell lacks a traced reset-completion page. Verify recovery links, error states, and token revocation timing. [Profile](../../clapp-dashboard/src/features/profile/pages/Profile.tsx) · [Employee client](../../clapp-dashboard/src/features/employeeManagement/services/employeeService.ts) · [Auth client](../../clapp-dashboard/src/features/auth/services/authServices.ts) · [Auth controller](../../ClappN/src/main/java/biz/craftline/server/feature/usermanagement/api/controller/AuthController.java)

## IAM-005 · Review durable audit events

`GET /api/audit-events?limit=` requires `user.read` and returns recent authentication, denial and mutating API events visible to the caller's businesses and member actors. System administrators see the full list. `/audit-events` lists those rows, with limits 50, 100 and 200. Request bodies are not stored. [Audit controller](../../ClappN/src/main/java/biz/craftline/server/feature/audit/api/controller/AuditEventController.java) · [Testing](TESTING.md#durable-mutation-audit)

## Customer membership history

2026-12-29 · Customer membership history verified on isolated V68 with backend 96ffea1 and dashboard bcd1f82. GET /api/customer-app/home supplies subscriptions, previousSubscriptionId, purchasedOn, visits and seat-specific history to Profile → Subscriptions. Booking IDs link visit entries to appointment dates.

## Completed visit feedback

2026-12-29 · Customer visit feedback verified on isolated V69 with backend 6a6896c and dashboard 1155ee8. PUT /api/customer-app/bookings/{id}/feedback accepts rating and comment. GET /api/customer-app/home returns visitFeedback keyed by visible booking ID for the current author. V69__customer_visit_feedback.sql stores one row per booking with booking and user foreign keys. CustomerAppService.saveFeedback locks the booking and checks ownership and completion.

## Package duration and professional selection

CustomerAppPage and RebookVisit use CustomerHomeDTO visit durationMinutes for new subscriptions and missing historical lengths. POST /api/customer-app/bookings accepts previousBookingId with a subscription seat. CustomerAppService checks ownership, completion, store, seat and original service list. The server derives the shared window from the recorded duration or sums current durations with 30 minutes per missing value. Customer selection and scheduling exclude disabled, expired or locked accounts.
