# Gap analysis

Current completed, partial, pending and deferred feature status is in [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md). Update that annexure whenever a feature is completed.

## Open checks from 2026-12-28

- Live signed-in checks remain for the store Orders, Personnel and Customers tabs, coupon assignment and redemption, customer bookings and payments, date filters and store staff navigation.
- Customer messages appear in the seller inbox without web push.
- Delivery fees, optional areas and paid cash refunds before dispatch are implemented. Refunds after a delivery goes out still need a return policy, and a live signed-in check remains open.
- Customer delivery through the staff delivery steps still needs a live signed-in check.

## Source findings from the 2026-12-28 context refresh

Observed by reading backend `165774b` and fixed in backend `1b1b21e` and `42cf890`. [Testing](TESTING.md#lot-receipts-and-prepaid-booking-cancellation)

- **Lot receipts after V57.** Fixed. `LotSalesQuery` now counts all settled sales, including `PICKUP_COMPLETED` and `DELIVERED`.
- **Package prices in lot receipts.** Fixed. Each component unit receives its value-weighted share of the package price and discount. Package sales made before this change are split using current component prices, so those older receipts can move when component prices change.
- **Customer cancellation of a prepaid walk-in.** Fixed. `CustomerAppService.cancel` rejects a prepaid walk-in, and staff cancel it to refund the cash.

## Customer relationship pages

The vendor profile is browser-verified on one business. The customer-side seller activity view and multi-business scoping have only automated coverage. Chat notifications and unread counts are in place and still need a live two-way check. [Testing](TESTING.md#customer-relationship-pages)

## Salon staff availability

Professional shift scheduling, staff leave and staff service eligibility now feed slot search, employee choice and booking assignment. Professional selection, professional pricing, add-ons, package staffing, rebooking, membership history and visit feedback are completed. Local Chrome verified the package window and disabled-employee fixes at backend `d3e3037` and dashboard `2c4e85b`. Stores now choose whether paid add-ons extend the visit or keep the parent duration while staff can lengthen it. [Testing](TESTING.md#package-window-regression) · [Next plan](NEXT_PLAN.md)

## Shared modules

Scheduling hours, holds and waitlists, cash quotes with versions and deposits, serialized inventory, job cards, customer notices and branch reporting are implemented as a first slice. Lot inventory, public storefront and existing bookings stay in place. Local Chrome verified the staff pages and customer Updates on temporary NVC records. A follow-up pass transferred SN-TRANSFER-1 from Karmanghat to LBNagar and delivered the reminder for a confirmed booking on the next day. [Testing](TESTING.md#shared-modules)

## Customer home delivery

Cash-on-delivery placement is implemented. Linked pickup remains. Other active DELIVERY stores can appear in the customer catalog. Placement writes ORDER_ACCEPTED, and staff now move the order through the delivery steps to DELIVERED. Local Chrome verified CustomerShop placement, staff cash, Complete to DELIVERED and the customer purchase reload on temporary NVC stock. A follow-up pass verified SellerCart cart delivery and unlinked LBNagar discovery and placement. Online/remote booking first slice is implemented. Local Chrome verified customer ONLINE booking, meeting-link visibility after confirmation, staff session progress and cash completion. A follow-up pass verified staff New Booking, pay-now ONLINE cash, a missing meeting link and a prepaid staff subscription ONLINE visit. A later pass verified customer self-service subscription ONLINE booking.

## Lifecycle and payment statuses

Order lifecycle and payment status are now separate, and the requested pickup, delivery, in-store booking, home booking, exception and PAYMENT_* names are implemented. Local Chrome on Kavya verified Orders, POS Orders and Bookings after V57. Home delivery first slice is now implemented and verified for CustomerShop cash on delivery through DELIVERED. Online/remote booking first slice is implemented. Local Chrome verified customer ONLINE booking, meeting-link visibility after confirmation, staff session progress and cash completion. A follow-up pass verified staff New Booking, pay-now ONLINE cash, a missing meeting link and a prepaid staff subscription ONLINE visit. A later pass verified customer self-service subscription ONLINE booking. Customer purchase history was not rechecked after the remap. [Testing](TESTING.md#lifecycle-and-payment-statuses)

## Booking multiple services and walk-in payment timing

One booking can now request more than one service. Local Chrome on Kavya completed walk-in booking #7 for two services at ₹230.00 and subscription booking #8 for two entitled services without a second charge. A walk-in can be paid when it is created or when it is completed. Booking cash, completion, invoice and prepaid refund accept `booking.update`. No live customer service rep account was available to finish a walk-in in Chrome. [Testing](TESTING.md#walk-in-pay-at-booking)

## Booking invoice after completion

Completing a booking now attaches an invoice. Local Chrome on Kavya reused Invoice #2 for subscription booking #5 and created Invoice #3 for walk-in booking #6. A walk-in completion records cash for the current service selling price unless that cash was already collected at booking. Booking completion uses a dedicated cash, complete and invoice path under `booking.update`. [Testing](TESTING.md#walk-in-pay-at-booking)

## Staff home visits

Phase 2 staff home visits are implemented. Local Chrome on Kavya booked a walk-in home visit, blocked an overlapping employee slot, completed a subscription home visit, and still created an in-store subscription booking. The customer app and optional customer employee choice were added later. Later phases still cover delivery and B2B lots. Gateway checkout stays parked. Walk-in cash can be collected at booking or after completion. Booking create still requires the subscription term to include today, so a renewed term that starts later cannot be booked yet. [Testing](TESTING.md#staff-home-visits)

## Store subscription follow-up

Phase 1 store subscriptions are implemented for in-store cash sale and booking quota. Local Chrome on Kavya verified package list, sold subscription, complete, cancel restore, no-show consume, exhausted quota, unlimited visits, extra-seat assignment, renewal and the booking form quota error. Package create options and direct sell pick were verified on Kavya. Home visits were later verified on Kavya. Optional customer employee choice was added with the customer app. Later phases still cover customer-app subscription sale and B2B lots. Gateway checkout stays parked. Walk-in cash can be collected at booking or after completion. [Testing](TESTING.md#subscription-renewal-extra-seats-and-booking-quota-errors)

## Store offered product and lot stock screens

Stock columns for total, blocked, sold and remaining are implemented and were later confirmed in local Chrome on Kavya. [Testing](TESTING.md#store-offered-product-and-lot-stock)

## Lot purchase cost and sales receipt screens

The lot list, Add Lot price linking and completed-sales receipt dialog are implemented. Local Chrome on Kavya later confirmed the lot columns and receipt dialog. [Testing](TESTING.md#lot-purchase-cost-and-sales-received)

## Gateway capture and provider keys

POS can place a pending Razorpay or Stripe order. Local keys are placeholders, so a captured provider payment was not run. Configure real sandbox keys before treating gateway settlement as live-verified. Order 2 on Kavya was later shown as cancelled with its Razorpay payment still pending. [Testing](TESTING.md#cash-and-gateway-checkout)

## GST compliance live verification

V40 and the GST screens are implemented. The Kavya owner verified seller GST validation, catalog HSN/SAC fields and an untaxed checkout preview. [Owner checks](TESTING.md#owner-gst-screens-and-service-pricing) Platform settings as SYSTEM_ADMIN and a taxed sale with its invoice PDF remain open. Kavya still has no GSTIN, HSN/SAC or GST rates. GSTR-8 filing, TCS adjustment on returns, and section 9(5) notified services are not implemented. In-store place of supply uses the store or business state because POS billing has no customer state code. [Testing](TESTING.md#gst-compliance-flow)

## POS recovery live retest

The [previous loss on store change](TESTING.md#pos-store-switch-after-deactivation) is covered by the [session recovery fix](TESTING.md#pos-session-recovery). Local Chrome on Kavya restored cart, billing and unpaid cash after a live store switch. Isolated SQL deactivation was not repeated.

## Scoped POS order

Priority is provisional and reflects payment integrity and cashier workflow. The linked trace records source and verification boundaries.

- **GAP-601-01 · P0 · Tender state and provider evidence.** Gateway POS settlement now requires Razorpay signature and capture, or a paid Stripe session. Live capture still needs sandbox keys. The confirm endpoint now returns only an already completed payment and rejects pending ones. Razorpay and Stripe verification no longer reopen refunded payments. [Checks](TESTING.md#gateway-confirmation-guard) Webhooks now ignore late events that would move a settled payment backwards. [Webhook checks](TESTING.md#webhook-status-ordering) Outside the `prod` profile, webhook signatures are skipped when the webhook secret is a placeholder. [Payment trace](API_UI_MAPPING.md#pos-003--settle-tender-and-show-payment-status)
- **GAP-601-02 · P1 · Payment lookup and refund feedback.** POS-003/004 need the scoped backend transaction list contract, a transaction selection rule and accurate cancellation messaging. Depends on refund policy and transaction state. [Lifecycle trace](API_UI_MAPPING.md#pos-004--complete-cancel-or-refund)
- **GAP-601-03 · P1 · Invoice refresh and response fields.** POS-005 needs consistent invoice data after generation and a valid view model. Confirm invoice timing and the handling of discounted lines. [Invoice trace](API_UI_MAPPING.md#pos-005--generate-and-view-an-invoice)
- **GAP-601-04 · P1 · Cashier permission and status journey.** `/pos` requires `order.create`, while discount preview, order views, completion, refunds and invoicing require additional permissions. Confirm the intended operator roles and verify both authorized and denied paths. Cashier and finance responsibilities are pending approval. [Feature coverage](FEATURE_COVERAGE.md)

## Role-scoped onboarding

DEV-002 removed credential logs, added a platform-admin creation gate, aligned the dashboard create actions, and scoped newly provisioned owner roles to the business membership. Existing global grants need a separate owner decision. Database-backed onboarding verification remains open.

DEV-002 also added store-to-business validation and role delegation checks on assignment writes, authorization before employee provisioning, and in-memory employee workspace isolation. Existing grants, database-backed rollback and authenticated workspace verification remain open.

- **GAP-601-05 · P0 · Business provisioning authorization and credentials.** Confirm which accounts may create a business and whether the global owner role is required. Remove owner password data from the business client's console logging. [Business provisioning trace](API_UI_MAPPING.md#onb-001--create-a-business-and-provision-its-owner)
- **GAP-601-06 · P1 · Store and employee assignment ownership.** DEV-002 added store ownership and role delegation checks, authorization before account provisioning, and invitation after commit. The onboarding role selector contract and database and HTTP verification remain open. [Store trace](API_UI_MAPPING.md#onb-002--create-a-store-under-the-business) · [Employee trace](API_UI_MAPPING.md#onb-003--assign-an-employee-and-record-lifecycle)
- **GAP-601-07 · P1 · Workspace and employee data isolation.** Refresh effective permissions on valid workspace switches and isolate browser employee data by account and scope. Verify denial and failure states with two tenants. [Workspace trace](API_UI_MAPPING.md#onb-004--enter-the-assigned-workspace)

Business, store, employee and membership writes bind action permissions to the relevant business, including both businesses before employee transfers. Ordinary store edits preserve the existing owner. Authenticated verification remains open. [Backend assessment](BACKEND_ASSESSMENT.md#dev-002--business-and-store-write-permissions)

## Catalog-to-stock and promotions

- **GAP-601-08 · P1 · Catalog route parity.** Confirm which service and brand helpers are called by active actions, then align those contracts. Catalog edits need clear failure feedback and a verified ownership model. [Catalog trace](API_UI_MAPPING.md#cat-001--maintain-the-business-catalog)
- **GAP-601-09 · P1 · Stock and pricing consistency.** Confirm canonical master and offering IDs across stock receipt, active prices and reservation. Verify quantity reconciliation for direct adjustments and authoritative checkout pricing before treating the workflow as complete. [Stock trace](API_UI_MAPPING.md#cat-003--price-and-stock-a-store-offering)
- **GAP-601-10 · P1 · Promotion workspace and UI coverage.** Align list gating with `coupon.read`, derive or require a valid business for store-scoped create, and establish which screen owns active promotion management. Define required usage/update flows and verify preview versus saved order totals. [Promotion trace](API_UI_MAPPING.md#cat-004--create-and-activate-a-promotion)

## Customer registration and bookings

- **GAP-601-11 · P1 · Customer scoping and address ownership.** Align create scope with workspace selection, expose mutation failures, and establish whether linked addresses are required. Verify customer and address authorization consistently across detail and write paths, including loyalty adjustment. [Customer trace](API_UI_MAPPING.md#cus-001--register-and-maintain-a-scoped-customer) · [Address trace](API_UI_MAPPING.md#cus-002--maintain-a-linked-address)
- **GAP-601-12 · P1 · Booking scheduling and linkage.** Define appointment validation, related-record scope, conflict handling and lifecycle rules. Reconcile standalone and nested booking storage and verify an approved linking flow in the dashboard. [Booking trace](API_UI_MAPPING.md#bkg-001--create-and-manage-a-service-appointment) · [Order linkage trace](API_UI_MAPPING.md#bkg-002--associate-a-booking-with-an-order)

## Account and permission administration

- **GAP-ROLE-AUDIT · P1 · Mutation audit trail.** V39 stores authentication, denial and mutating API events. Live Thorough Test Business checks retrieved login, logout, customer, price, cash, completion, invoice, permission-deny and scope-deny rows through `GET /api/audit-events`. Lot sale `performedBy` now uses the current user. `/audit-events` lists those rows for accounts with `user.read`. Isolated V39 upgrade remains open. `STORE_ADMIN` is now seeded; the thorough fixture account is still unprovisioned. [Testing](TESTING.md#dashboard-audit-view) · [Grant alignment](TESTING.md#cash-first-role-grant-alignment)
- **GAP-601-13 · P1 · Account and role mutation contracts.** Replace the UI's status and role/permissions assumptions with the approved backend actions and request fields. Verify each mutation by reloading server state and checking resulting access. Decide whether individual override writes belong in MVP. [User administration trace](API_UI_MAPPING.md#iam-001--maintain-scoped-user-accounts) · [User role trace](API_UI_MAPPING.md#iam-003--assign-user-roles-and-individual-permissions)
- **GAP-601-14 · P1 · Recovery completion and revocation.** Confirm whether the dashboard must own the reset-completion screen, and verify the full recovery and session invalidation lifecycle in an authorized test environment. [Account lifecycle trace](API_UI_MAPPING.md#iam-004--change-or-recover-credentials-and-end-sessions)
