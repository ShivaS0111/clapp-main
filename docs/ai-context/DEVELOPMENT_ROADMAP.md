# Development roadmap

Current pending tasks and next implementations are in [NEXT_PLAN.md](NEXT_PLAN.md). Current completed, partial, pending and deferred feature status is in [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md). Professional pricing is verified. Service add-ons verified on an isolated V67 restore with backend 55b45e8 and dashboard 2d1b2f2. Main backend and database remain on V66. Package staffing verified on an isolated V68 restore at backend a82628b and dashboard c91c446. The main local database remains at V66. Customer rebooking verified in Chrome on an isolated V68 restore at backend 4160ff5 and dashboard 6064e03.

### Follow-ups from the 2026-12-28 context refresh

Implemented and committed. Lot receipts count all settled sales and split package revenue by component value. Prepaid walk-in bookings are cancelled by staff. Remaining check: the prepaid message in the live customer app and the price snapshot on a new package sale. [Gap analysis](GAP_ANALYSIS.md#source-findings-from-the-2026-12-28-context-refresh)

### Salon staff availability

Shifts, leave and service eligibility now feed customer slots and booking assignment. Local Chrome verified the `/scheduling` rota and the remaining eligible customer times. Professional selection on catalog booking is done. 2026-12-29 · Customer membership history verified on isolated V68 with backend 96ffea1 and dashboard bcd1f82. 2026-12-29 · Customer visit feedback verified on isolated V69 with backend 6a6896c and dashboard 1155ee8. [Testing](TESTING.md#salon-staff-availability) · [Next plan](NEXT_PLAN.md)

### Shared modules

Hours, holds, waitlists, cash quotes, serial tracking, job cards, customer notices and branch reporting are in place. Local Chrome transferred a serial from Karmanghat to LBNagar and showed the reminder notice for tomorrow's confirmed booking. The salon staff-availability slice is the first vertical follow-up. [Testing](TESTING.md#shared-modules)

### Customer home delivery

Cash-on-delivery placement, wider store discovery and the staff delivery workflow through DELIVERED are implemented. Delivery fees, delivery areas and paid delivery refunds remain open. Local Chrome placed, collected cash and completed one CustomerShop delivery, then verified SellerCart cart delivery and unlinked LBNagar discovery and placement. [Testing](TESTING.md#customer-home-delivery)

### Online/remote booking

ONLINE service and booking location, customer and staff placement, cash pay now or after completion, SESSION_* lifecycle and an optional meeting link are implemented. STORE, HOME and BOTH stay unchanged. Local Chrome verified customer ONLINE booking through BOOKING_CLOSED, then staff New Booking with Pay now, a session with no meeting link, and a prepaid staff subscription ONLINE visit. A later pass verified customer self-service subscription ONLINE booking. [Testing](TESTING.md#online-remote-booking)

### Orders list filters

The orders screen now has date presets, a custom range, status tabs and latest-first sorting. Follow up only if server-side paging is needed for larger stores. Order lifecycle and payment status are now separate ClApp lists.

### Walk-in pay-at-booking

Walk-in pay-at-booking and pay-after-completion are both available. Follow up with a live customer service rep completion when that account exists.

### Dashboard audit view

The dashboard audit list is in place. Isolated V39 upgrade remains open.

### Business capabilities

[Capability engine](CAPABILITIES.md) initial scope implemented. Local Flyway V55 and V56 applied. Chrome on Kavya verified `/capabilities` on desktop and a 390px viewport. Follow up with hosted CI, staging and production rollout, and additional policies as business workflows require them.

### Seller Web Push

Chrome background and closed-tab delivery verified locally. Production requires its own signing settings per [push setup](../../ClappN/docs/SELLER_WEB_PUSH.md).

### Seller alerts and subscription visits

The dashboard bell now reads the saved seller inbox. Remaining follow-up is native seller push, which the user deferred, and production rollout of V55 with the updated dashboard.

### [Customer marketplace](TESTING.md#customer-marketplace)

Mobile Chrome viewport checked. Active subscription checked. Follow up on a physical phone. Cross-business matching of unbranded products would need shared product identifiers.

### [Paid pickup refund](TESTING.md#paid-pickup-refund)

Local Chrome placed and paid pickup 52. The Kavya owner refund button stayed disabled without `order.refund`. Next sign in a `CUSTOMER_SERVICE_REP` or another account that holds `order.refund`, then confirm cash returned and reload the customer purchase. Review any pre-V52 pickups individually before enabling refunds on them.

## Standalone seller website

Future work requested 2026-12-28. Host a seller page as its own website, restricted to one business or store, where customers can sign in, buy products and book services. Reuse the store-scoped customer-app endpoints and the seller activity view. Decisions needed: domain or subdomain mapping, customer sign-up for that seller, branding and seller-scoped sessions.

## Customer relationship pages

Implemented, including chat notifications and unread counts, bookings, subscriptions, payment details and per-store coupon and promotion assignment. Follow-ups: browser-verify the customer-side view and a live two-way chat, add web push for messages, and consider paging for long histories.

## Customer dashboard

Pickup implemented. Product delivery first slice uses cash on delivery and lists other active DELIVERY stores. Staff manage deliveries through the delivery workflow. Fees, delivery areas and uncollected reservation policy remain open. Local Chrome verified CustomerShop cash delivery through DELIVERED, SellerCart cart delivery and unlinked-store discovery.

Proposed sequence from ASSESS-701. Tasks without an explicit status are unassigned, with implementation pending approval and verification pending. Priorities reflect customer data, payment integrity, and workflow dependencies. DEV-001 records the proposed first-release scope for owner review.

## DEV-001 · P0 · Confirm MVP and verification scope

- Status: cash-first product scope and role boundaries approved. Owner: Codex for documentation. Verification environment confirmation remains open under DEV-008. [Approved MVP scope](MVP_SCOPE.md)

- Scope and objective: agree the initial release workflows, actor roles, store/business boundaries, tender types, invoice timing, and whether bookings or recovery must ship. Record the paired revisions and an isolated environment for MySQL and provider sandbox checks.
- Dependencies and blockers: owner decisions and access to a suitable test environment.
- Acceptance: record approved workflow IDs, exclusions, acceptance checks, role/tenant rules and permitted test data. Use the approved set as the denominator only if a percentage is later requested.
- Next action: seek approval for DEV-002. Use DEV-008 to confirm an authorized isolated verification environment.

## DEV-002 · P0 · Protect onboarding credentials and tenant boundaries

- Status: in progress. Owner: Codex. Credential logs removed. Platform-admin creation and membership-only new owner grants implemented. Dashboard build and tests passed. Backend passed 75 of 76; the failure concerns the unchanged business-type permission catalog. Browser and database verification remain pending.

- Scope and objective: remove password-bearing business request logs. Enforce the agreed business creation and owner-role policy. Review permission attribution, store/business linkage, role delegation, and employee cache isolation across accounts.
- Dependencies and blockers: approved MVP actor boundaries are recorded. Details of global owner role removal and existing membership handling need source review and policy confirmation if the implementation would change established behavior.
- Acceptance: business payload logging excludes credentials, scoped onboarding grants only approved roles, mismatched tenant records are denied, and two-account tests show no stale employee data after logout or workspace changes.
- Assignment ownership: employee and membership writes now validate that assigned stores belong to the paired business. All 54 targeted backend tests passed. Database-backed verification remains open.
- Delegation and provisioning: membership and employee role grants are checked in the destination business. Employee email provisioning authorizes before account creation and schedules the invite after commit.
- Employee workspace isolation: removed persistent lists and verified scope transitions and late-response handling in a browser with mocked requests. Authenticated two-account verification remains open.
- Request workspace: mismatched pairs are denied, store-only requests derive the business, and dashboard switches refresh context with consistent selections. The 101 targeted backend tests, nine frontend tests, build and mocked browser verification passed.
- Target authorization: employee and membership writes now check action permissions in the target business. Employee transfers check both ends and platform bypass uses account-derived unrestricted scope.
- Business and store writes now check target-business action permissions. Store creation requires an existing owning business. Ordinary store updates preserve ownership.
- Next action: proceed to DEV-003 cash-first tender work. Verify owner login, store and employee writes, and account switching in the isolated environment under DEV-008. Handle existing global grants separately after an owner decision. [Onboarding and scope gaps](GAP_ANALYSIS.md) · [Backend assessment](BACKEND_ASSESSMENT.md)

## DEV-003 · P0 · Enforce cash-first tender state

- Status: implemented, authenticated verification pending. Owner: Codex. Pending cash placement, explicit receipt and separate paid completion are wired in POS. The cashier completion grant is scoped to the dedicated action.
- Scope and objective: support explicit cash confirmation and a separate completion action. Keep gateway tender and provider refunds outside the launch workflow. Gateway verification and webhook ordering belong to a later release.
- Dependencies and blockers: DEV-001 cash-first policy. Coordinate authorization changes with DEV-002 and confirm cash reversal semantics if needed.
- Acceptance: checkout shows supported tender options, records cash and order state consistently, and does not promise gateway settlement or provider refund. Verify persistence and repeat submission behavior.
- Next action: proceed to DEV-005 to align cancellation messaging and enforce invoice timing. Verify cash placement through completion in the paired environment under DEV-008. [POS-003 map](API_UI_MAPPING.md#pos-003--settle-tender-and-show-payment-status) · [Paid completion](BACKEND_ASSESSMENT.md#dev-003--paid-cash-completion)

## DEV-004 · P1 · Restore repeatable build and test checks

- Status: local dashboard type-check, all 39 configured tests, and production build passed. Backend unit selection previously passed all 757 tests, and all six focused store offered service tests passed. Owner: Codex. CI and staged workflow verification remain open.
- Scope and objective: fix or appropriately exclude the inactive offers page from the supported TypeScript perimeter, diagnose existing unit test fixture discrepancies, and establish repeatable local and CI checks for both repos.
- Dependencies and blockers: none for investigation. Any change to CI or test exclusions requires separate scope approval.
- Acceptance: the agreed type-check/build and targeted tests pass, or each retained exclusion has evidence and a tracked follow-up. Record results against paired revisions.
- Next action: verify the dashboard checks in CI and continue paired workflow verification under DEV-008. Local dashboard lint passes with zero errors and zero warnings. CI runs lint, tests, and build, and has no type-check step. [Testing](TESTING.md)

## DEV-005 · P1 · Complete cash order fulfillment and invoicing

- Status: implemented, authenticated verification pending. Owner: Codex. Cancellation messaging, paid-and-completed invoice issuance, invoice display and shared PDF transport implemented.
- Scope and objective: align cash order cancellation/completion actions and permissions, cancellation messaging, invoice timing, DTO rendering, refetch and PDF access.
- Dependencies and blockers: DEV-001 scope and DEV-003 tender behavior. Cash reversal policy is open. Gateway transaction selection and refunds are deferred.
- Acceptance: cancellation accurately reports its stock and payment effects, completion converts reserved inventory once, and eligible invoices render authoritative totals and download for an authorized user.
- Next action: verify live PDF download and the paired workflow in DEV-008. Proceed to DEV-004 to reconcile remaining local checks. [POS-004 and POS-005](FEATURE_COVERAGE.md) · [API/UI mapping](API_UI_MAPPING.md)

## DEV-006 · P1 · Reconcile catalog identity, inventory and promotion contracts

- Scope and objective: fix active URL mismatches, align master/offer/lot identifiers and price precedence, verify stock adjustments, and connect approved promotion management actions to their APIs.
- Dependencies and blockers: DEV-001 catalog and stock policies, DEV-002 scope policy, and a clean test schema for database coverage.
- Acceptance: a store offering can be stocked and priced, displays the same stock and price used by checkout, and a scoped promotion produces reconciled preview and saved totals.
- Manual lot updates and deletion reconcile aggregate inventory and record signed adjustments in the same transaction. Product Details lot selling-price creation and versioned updates passed isolated MySQL custom-permission checks. The owner-approved FEFO selling-price rule resolves catalog, promotion preview and checkout consistently across distinct offering, lot and master IDs. Coupon and automatic promotion calculations, stale price confirmation and saved checkout totals passed. V24 corrects cancellation usage from the ledger, and new orders record accurate promotion-specific redemption amounts and reverse cancelled redemptions. Next action: verify coupon administration writes with custom permissions. Historical stock corrections, historical completed-order attribution and aggregate-only entry paths require separate reconciliation evidence. [Testing](TESTING.md) · [Catalog capability map](FEATURE_COVERAGE.md) · [Gaps](GAP_ANALYSIS.md)

## DEV-007 · P1 · Align account and customer administration

- Scope and objective: bind account enabled-state and role changes to supported contracts; align business-only customer creation and loyalty/address ownership; add recovery or booking flows only when the owner confirms MVP scope.
- Dependencies and blockers: DEV-001 role, recovery and booking decisions, and DEV-002 authorization rules.
- Acceptance: the UI reports success only after persisted account/customer state matches the request. Scope rejection preserves data. Any approved recovery/booking flow has an explicit lifecycle and scoped acceptance result.
- Next action: replace the account status UI payload with the approved enabled-state contract and verify round-trip persistence. [Account and customer maps](API_UI_MAPPING.md) · [Gaps](GAP_ANALYSIS.md)

## DEV-008 · P0 release gate · Verify the paired deployment

- Scope and objective: exercise the approved cash-first workflows on paired builds with isolated tenant data. Verify fresh and upgrade schema behavior, CI outcomes, staging smoke, cash lifecycle and operational rollback.
- Dependencies and blockers: DEV-001 environment and approved workflows, DEV-004 repeatable checks, and resolution or explicit disposition of P0 and MVP defects above.
- Acceptance: record paired CI and staging evidence, migration readiness, authorized and denied tenant checks, cash and inventory reconciliation, and browser results against agreed criteria. Identify evidence still missing before release approval.
- Next action: verify the updated backend job and dashboard on paired hosted CI runs. Confirm the staging deployment, tenant fixture, and rollback inputs with the owner. [Readiness criteria](PROJECT_STATUS.md) · [Testing](TESTING.md)
