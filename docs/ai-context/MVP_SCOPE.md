# Cash-first MVP scope and verification

## DEV-001 · Product scope approved

The owner replied `approve cash-first` to the first-release proposal and role boundaries on 2026-12-09. This decision sets the product scope and acceptance criteria. It did not identify or authorize a test environment. [Capability map](FEATURE_COVERAGE.md) · [Readiness assessment](PROJECT_STATUS.md)

## First release

1. **Business and store onboarding.** An approved operator creates a business, provisions its owner and creates a store. The owner can assign staff within that business and enter the correct workspace. Include ONB-001 through ONB-004.
2. **Catalog and stock.** An authorized operator creates a business product or service, offers it at the store, and sets applicable pricing and stock. Include CAT-001 through CAT-003. Service catalog entries are in scope, while scheduling is deferred.
3. **Checkout and fulfillment.** A cashier places a store-scoped order, sees server-calculated amounts, records cash and completes or cancels the order. An authorized finance operator issues or retrieves the invoice after settled payment and order completion. Include POS-001, the cash subset of POS-003, the completion/cancellation subset of POS-004, and POS-005.
4. **Customer account and operational access.** Include scoped customer CRUD (CUS-001). Operator login is part of ONB-004, and in-session password change is the launch subset of IAM-004.

Deferred for the cash-first baseline: gateway payments and provider refunds, bulk catalog assignment, standalone linked address management (CUS-002), appointment scheduling and order/booking linkage (BKG-001 and BKG-002), self-service password reset completion, and advanced promotion management. Basic promotional checkout (POS-002/CAT-004) and standalone account/role administration (IAM-001 through IAM-003) were not included in the approved launch summary and are treated as outside the launch baseline pending explicit inclusion. Owner and staff provisioning in ONB-001 and ONB-003 remain in scope.

### Tender and invoice policy

- Cash is the launch tender. The cashier explicitly records cash received and completes the order separately. Cancellation releases reserved stock. Finance issues invoices after payment is recorded and the order is completed. The MVP cancellation path does not include provider refunds. Cash reversal or cancellation after receipt needs an explicit policy before it is offered as a supported action.

## Approved actor and tenant boundaries

- Platform administrator creates the business and provisions its owner.
- Business owner manages stores and delegates scoped staff roles within that business.
- Store manager maintains offerings, prices and stock and oversees fulfillment for assigned stores.
- Cashier creates orders for assigned stores. Finance operations such as refunds and invoice issuance require explicitly approved permissions. One person may hold both responsibilities when authorized.
- Tenant-scoped actions operate only on the assigned business/store pair. Verify denied reads and writes across two businesses, and ensure scope changes and logout do not expose earlier browser cache entries.

## Acceptance checks

- Provision a new business, owner, store and employee. Check durable assignments and later login visibility. Reject reassignment to a foreign business/store. Confirm no console log contains owner credentials.
- Receive product stock for an offering and set its price. Place a scoped POS order and check server amounts, order ID, status and reservation. Confirm completion converts the reservation to a sale, while cancellation releases it once.
- Match saved tender state to explicit cash confirmation. Verify that gateway choices are unavailable in the MVP checkout and the UI does not promise provider refunds. Verify the invoice issuance point, totals, refresh and PDF download.
- Create and retrieve a customer in each supported scope. Verify access denial for another tenant and display rejected actions clearly. Verify any approved optional workflows with their own acceptance checks before counting them.
- Run the agreed build, type-check and relevant unit checks for both revisions. Run isolated MySQL migrations on a fresh schema and an upgrade fixture, then exercise the scoped workflows in a browser. Record revision, environment, expected outcome and actual result in [testing](TESTING.md).

## Baseline and environment

Candidate pair: ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` and dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea`. Both are clean. The backend CI already defines an isolated MySQL 8 service and a thorough test profile. Use those as the starting point for the paired browser environment, with two synthetic tenants, fake customers, role-specific test accounts, and a mail catcher. No browser/staging environment was identified or authorized by the owner. DEV-008 tracks confirmation or provisioning. A provider sandbox is outside the cash-first release gate. [Backend CI](../../ClappN/.github/workflows/ci.yml)

## Scope accounting

The approved launch references 13 capability IDs at the exact scope above, including the limited cash, lifecycle and password-change variants. Use the approved sub-scopes and acceptance checks if a readiness percentage is requested. No percentage has been calculated, and no capability has received end-to-end verification from this approval.
