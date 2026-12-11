# Handover

## DEV-004 · Hosted dashboard verification pending

The dashboard CI workflow runs on pushes and pull requests. The current dashboard fixes are local working-tree changes based on `906ccf724de91f6e762a773d05e9683f55ea70ea`. GitHub returned 404 for the unauthenticated Actions lookup and no cached credential was available for an authenticated read. No hosted result covers the pending changes. [Testing](TESTING.md)

Next, confirm the changes to publish on a CI branch and obtain GitHub access to verify the resulting run.

## DEV-004 · Dashboard lint clean

Resolved all 21 hook dependency warnings and eight Fast Refresh warnings. Dashboard lint passes with zero errors and zero warnings. [Testing](TESTING.md)

Next, verify the dashboard checks in CI and continue paired workflow verification under DEV-008.

## DEV-004 · Dashboard lint passes

Fixed the final seven dashboard lint errors. Lint passes with 29 warnings. [Testing](TESTING.md)

Next, address React hook dependency and Fast Refresh warnings.

## DEV-004 · Remaining dashboard unused-variable findings cleared

Cleared the remaining 38 unused-variable findings. Dashboard lint reports seven errors and 29 warnings, with zero unused-variable or hook-order errors. [Testing](TESTING.md)

Next, fix the seven remaining dashboard lint errors.

## DEV-004 · Showcase, dashboard, and shared component unused bindings cleared

Cleared 47 lint errors in the showcase, dashboard, and shared components. Dashboard lint reports 45 errors and 29 warnings, with zero hook-order errors. [Testing](TESTING.md)

Next, clear the remaining dashboard unused-variable findings.

## DEV-004 · Coupons, offers, packages, lots, and brands unused bindings cleared

Cleared 23 unused-variable findings across the five features. Dashboard lint reports 92 errors and 29 warnings, with zero hook-order errors. [Testing](TESTING.md)

Next, remove unused imports and variables in the showcase, dashboard, and shared components.

## DEV-004 · User and employee management, approvals, and customers unused bindings cleared

Removed eight unused bindings across six dashboard files. Dashboard lint reports 115 errors, 29 warnings, and zero hook-order errors. [Testing](TESTING.md)

Next, remove unused imports and variables in coupons, offers, packages, lots, and brands.

## DEV-004 · POS, orders, and invoices unused bindings cleared

Removed unused imports, bindings, and unreferenced handlers from POS and order management. ESLint reported zero unused-variable errors in POS, orders, and invoices after the edits. Dashboard lint reports 123 errors and zero hook-order errors. [Testing](TESTING.md)

Next, remove unused imports and variables in user and employee management, approvals, and customers.

## DEV-004 · Business and store page unused bindings cleared

Removed 41 unused imports, hook result bindings, and local handlers from business and store forms and pages. Dashboard lint reports 186 errors and zero hook-order errors. [Testing](TESTING.md)

Next, remove unused imports and variables in the POS, orders, and invoice features.

## DEV-004 · Catalog page unused bindings cleared

Removed unused imports, hook result bindings, and local helpers in the master product and service, store offering, category, and business type pages. The product page now reads loading state directly from its existing query hook. Dashboard lint reports 227 errors and zero hook-order errors. [Testing](TESTING.md)

Next, remove unused imports and bindings in the active business and store pages and their forms.

## DEV-004 · Dashboard hook-order lint cleared

Reports, price history, and business details mount data-loading hooks after permission or route ID checks. The legacy business editor calls its business hook unconditionally and skips fetching outside edit mode. Product search calls its fetch function from the effect. The store lookup hook and its callers now use a hook name. Full dashboard lint reports zero hook-order errors. [Testing](TESTING.md)

Next, triage unused-variable lint findings and start with unused imports and bindings in the recently touched catalog pages.

## DEV-004 · Approval and user management hook order fixed

Approval requests and user management mount their stateful content after the existing read permission checks. Both pages report zero hook-order errors. Dashboard lint reports 17 hook-order errors and 297 errors overall. [Testing](TESTING.md)

Next, fix the remaining 17 hook-order errors across the business pages, price history, reports, and product and store hooks.

## DEV-004 · Coupon and offer management hook order fixed

Coupon and offer management mount their stateful content after the existing read permission checks. Both pages now report zero hook-order errors. Dashboard lint reports 37 hook-order errors and 317 errors overall. [Testing](TESTING.md)

Next, fix the 20 hook-order errors in approval requests and user management.

## DEV-004 · Category and store list hook order fixed

Category management and the store list mount their data-loading components after the existing read permission checks. Both pages now report zero hook-order errors. Dashboard lint reports 65 hook-order errors and 345 errors overall. [Testing](TESTING.md)

Next, fix the hook-order errors in coupon and offer management.

## DEV-004 · Master catalog hook order fixed

The master product and service catalog pages mount their data-loading components after the existing read permission checks. Both pages now report zero hook-order errors. Dashboard lint reports 98 hook-order errors and 378 errors overall. [Testing](TESTING.md)

Next, fix the hook-order errors in category management and the store list.

## DEV-004 · Store offering hook order fixed

The store offered product and service pages mount their data-loading components only after the existing read permission check passes. Both files now report zero hook-order errors. Dashboard lint reports 139 hook-order errors and 419 errors overall. [Testing](TESTING.md)

Next, apply the same permission-gate split to the active master product and service catalog pages, which have 22 and 19 hook-order errors respectively.

## DEV-004 · TypeScript-aware ESLint baseline established

Dashboard ESLint now parses TypeScript and TSX, recognizes JSX references and browser globals, and applies TypeScript-aware unused variable and redeclaration rules. The CI lint command parses all 438 files and exits 1 with 483 errors and 29 warnings. Type-check and all 39 tests passed. [Testing](TESTING.md)

Next, fix the hook-order violations in the active store offered product and service pages, then rerun lint and compare the counts.

## DEV-004 · Dashboard CI lint baseline recorded

Codex reproduced the CI lint command locally. It exits with 377 errors and two warnings, including 376 fatal parse errors from the default JavaScript parser. A temporary TypeScript parser override parsed all 438 files and exposed 1,318 errors and 29 warnings under the existing rules. Dashboard CI runs install, lint, tests, and build in order, and has no type-check step. [Testing](TESTING.md)

Next, establish a TypeScript-aware ESLint configuration with the correct globals and rule equivalents, then triage the resulting lint findings before changing the CI workflow.

## DEV-004 · Dashboard type-check passing

Codex aligned the package, inventory lot, and business write contracts, fixed select styles and the duplicate dashboard import, and matched React declarations to the React 18 runtime. The unused `DynamicRoutes.tsx` file joins the documented legacy exclusions. `npm.cmd run typecheck`, all 39 tests, and the dashboard production build passed. [Testing](TESTING.md)

Next, check the dashboard CI lint baseline and compare the CI steps with the passing local type-check, test, and build commands. Paired staging and live workflow verification remain open.

## DEV-004 · Store and business-store filter types repaired

Codex aligned store names and business filters with the API fields. The store order tab now distinguishes completed and cancelled orders and reads nested payment data. Live order completion remains available through the order details route, and the store list no longer shows unwired process, ship, or refund controls. [Testing](TESTING.md)

Next, resolve the final 13 dashboard type diagnostics across package and lot hooks, business data, shared select styles, dashboard and legacy routes, and the React DOM declarations.

## DEV-004 · Product and service catalog payloads aligned

Codex aligned catalog action hooks with write forms. Product updates preserve description, category and brand identifiers, images, and the optional default amount. Service writes convert amount and duration to numbers and preserve type and image fields during status changes. [Testing](TESTING.md)

Next, resolve store form, store list and details, and business-store filter type diagnostics.

## DEV-004 · User and employee management types repaired

Codex removed unsupported props from permission-gated actions, used the supported badge variants, and pointed the employee context exports at the roles and permissions provider already used by the employee page. [Testing](TESTING.md)

Next, align product and service catalog action payloads with their create and update contracts.

## DEV-004 · Route role and permission types reconciled

Codex made auth and route configuration use the shared role type, defined the existing backend `store.settings` permission in the dashboard catalog, and corrected the role key in the examples. Promotion and invoice route allowlists retain their existing entries. [Testing](TESTING.md)

Next, resolve the user and employee management type errors in the permission-gated actions, role context, and badges.

## DEV-004 · Shared exports and access-control display repaired

Codex aligned shared hook type exports with their definitions, restored the vendor provider export, and updated the access-control views to read the current auth user fields. [Testing](TESTING.md)

Next, reconcile the role and permission types in `ProtectedRoute`, `MasterPage`, and the shared permission definitions and examples.

## DEV-004 · Feature exports repaired

Codex replaced unresolved feature directory exports with exports from existing modules, selected the business type hooks used by the active page, and distinguished the API and card permission types. The dashboard type-check reports zero diagnostics in feature `index.ts` files. [Testing](TESTING.md)

Next, repair the remaining shared exports in `src/common/hooks/index.ts` and `src/components/index.ts`, and resolve the shared `core.tsx` diagnostics.

## DEV-004 · Coupon, offer, and package row types repaired

Codex removed the unsupported `variant` prop from the desktop and mobile `GatedButton` actions in all three rows. Those buttons use native button props and their existing permission checks. [Testing](TESTING.md)

Next, trace the feature `index.ts` exports that refer to missing modules and repair them against the existing files.

## DEV-004 · Legacy business pages excluded from dashboard type-checks

Codex confirmed that only the deprecated router mounts `BusinessPageNew` and `BusinessFormPage`. Removed the unused import from `MasterPage` and excluded both legacy files from the root and app TypeScript configurations. The active business directory, onboarding modal, and detail route still compile in the checked project. [Testing](TESTING.md)

Next, resolve the 18 type diagnostics across the coupon, offer, and package row components.

## DEV-004 · Category service types repaired

Codex restored the shared category response type, used the category path endpoint for ID lookup, and aligned the legacy admin dashboard with the response envelopes. Category search still sends a query parameter while the controller expects a body, and the delete controller returns the category path. Track those runtime contracts under DEV-006. [Testing](TESTING.md)

Next, trace consumers of `BusinessPageNew` and `BusinessFormPage` and resolve their 20 type diagnostics within the supported dashboard scope.

## DEV-004 · Store offered service types repaired

Codex separated service offering writes from price display, and restored the nested price in the backend response mapper. The dashboard type-check reports zero diagnostics in the feature. [Testing](TESTING.md)

Next, resolve the category service type diagnostics against the current category API.

## DEV-004 · Card and Modal tests migrated

Codex migrated the five Card and Modal tests to Vitest with jsdom and removed the last per-file test exclusions. [Testing](TESTING.md)

Next, resolve the store offered service type diagnostics against the catalog service and pricing contracts.

## DEV-004 · Business directory test migrated

Codex moved the obsolete business page test to `BusinessListPage`, which owns the active Add Business modal. The Vitest test covers the required owner fields, six-character password minimum, and the mocked create request. [Testing](TESTING.md)

Next, migrate the remaining excluded Card and Modal component tests to Vitest and resolve their type diagnostics.

## DEV-004 · Report tests running in Vitest

Codex migrated the report hook tests to React Testing Library `waitFor`, enabled the report suite with jsdom, and removed an unused report service import. The eight report tests run against the current fixture-backed service. [Testing](TESTING.md)

Next, migrate the business page tests to the same Vitest setup and resolve their type diagnostics against the active business page.

## DEV-004 · Deprecated router excluded from dashboard type-checks

Codex traced the dashboard entry point from `index.html` through `src/main.tsx` and `src/App.tsx` to `src/MasterPage.tsx`. The deprecated `AppRoutes.tsx` has no repository consumers. Both dashboard TypeScript configurations exclude that file from their root lists. [Testing](TESTING.md)

Next, reconcile the 29 type diagnostics in `src/tests/components/reports.test.ts` with the current report APIs and test runner configuration.

## DEV-004 · Privileges page types repaired

Codex aligned role selection and permission grouping with the existing service models, passed counts to `PermissionStats`, and disabled permission changes while the role data is loading or needs a reload after failure. The dashboard type-check reports 264 diagnostics across 61 files. [Testing](TESTING.md)

Next, trace consumers of the deprecated router and resolve its 29 type diagnostics within the supported dashboard scope.

## DEV-004 · POS feature type diagnostics cleared

Codex aligned delivery and order history with the available order fields, and used the server order total for shared payment initiation. Delivery management displays the delivery attached to the order. The standalone delivery form could not attach its record to the order and was removed. [Testing](TESTING.md)

Next, resolve the 24 type diagnostics in the privileges page against the existing role and permission contracts.

## DEV-004 · Active POS cart and order types repaired

Codex aligned cart discount inputs, order hook results, badge variants, and payment details with their data contracts. The dashboard type-check reports 306 diagnostics across 66 files. [Testing](TESTING.md)

Next, resolve the 17 remaining POS diagnostics in delivery management, order history, and the shared payment components and hooks.

## DEV-004 · POS page diagnostics cleared

Codex confirmed `MasterPage.tsx` mounts `POSPage_refactored.tsx`, which already reads nested prices and had zero diagnostics of its own. All 13 page diagnostics came from `POSPage.tsx`. That page now uses nested prices and fields from `OrderDTO`. [Testing](TESTING.md)

Next, resolve diagnostics in the active POS cart, order list, order details, and the hooks those components use.

## DEV-004 · Store offered product types repaired

Codex aligned the product views with nested prices and lot-based stock, and removed offering form fields that the save path did not persist. The dashboard type-check reports zero diagnostics in `src/features/storeOfferedProduct` and 337 across 74 files overall. [Testing](TESTING.md)

Next, resolve the active POS page type diagnostics, including its handling of the nested store product price.

## DEV-004 · Dashboard JSX repaired

Codex removed the unmatched closing tag in the inactive offers page. The root dashboard type-check now reports 401 type diagnostics across 79 files. [Testing](TESTING.md)

Next, resolve the store offered product type errors. The detail page, listing page, and modal account for 60 diagnostics.

## DEV-004 · Backend unit suite passing

Codex updated four stale fixtures and added the business-type write permissions to the RBAC seed catalog. All 757 selected backend unit tests passed. [Testing](TESTING.md)

Next, fix the JSX syntax in the inactive offers page and rerun the dashboard type-check to establish the semantic diagnostic baseline.

## DEV-004 · Local verification baseline recorded

Owner: Codex. The dashboard type-check reports six syntax diagnostics from an extra closing tag in the inactive offers page. An in-memory correction cleared syntax diagnostics and exposed 401 semantic diagnostics across 79 files. The selected backend unit run passed 752 of 757 tests. Four failures are fixture discrepancies and one is the missing business-type permission catalog entries. Application source and test files were unchanged. [Testing](TESTING.md)

Next action: reconcile the four backend fixtures and the business-type permission catalog with the current contracts. Then correct the offers JSX and work through dashboard type errors by affected feature.

## DEV-005 · Authenticated invoice downloads implemented

Owner: Codex. Order details and invoice management download PDFs through the shared client. The request preserves binary handling, authentication, workspace headers and token refresh. Invalid or denied responses do not open a download. All 25 dashboard tests and the production build passed. A mocked browser check verified the PDF bytes and download filename after token refresh. Live download and a file written to disk remain unverified. [Testing](TESTING.md)

Next action: start DEV-004 by checking the current dashboard type-check and backend test failures before paired release verification under DEV-008.

## DEV-005 · Cancellation and invoice timing implemented

Owner: Codex. Cancellation prompts describe stock release and the existing payment record. Paid cash orders no longer show cancellation or provider refund actions in order details. Invoice issuance requires target-business permission, a completed order and recorded payment matching the saved total. Order details renders the order and returned invoice using their actual API fields. All 74 targeted backend tests, 22 dashboard tests, the production build and a mocked browser fixture passed. [Testing](TESTING.md)

Next action: verify the authenticated invoice PDF download path and align it with the shared client. The isolated paired deployment, existing cashier finance grants and paid cash reversal policy remain open.

## DEV-003 · Paid cash completion implemented

Owner: Codex. Cash completion requires a recorded receipt matching the saved total. Repeat completion does not convert reservations into sales twice. Cashiers can use scoped `order.complete` without `order.update`. The POS Orders tab and order management show the separate action after receipt. All 77 targeted backend tests and 20 dashboard tests passed. The production build and a browser check with mocked responses passed. Authenticated verification, deployed role alignment and MySQL concurrency remain open. [Testing](TESTING.md)

Next action: start DEV-005 by aligning cancellation messaging with stock release and enforcing invoice generation after payment and completion. Paid cash reversal still requires an owner decision.

## DEV-003 · POS cash receipt wired

Owner: Codex. The active POS places a pending cash order, displays the saved total and records cash using that order ID. Failures leave the receipt open for retry. The cashier can leave it pending and resume from the POS Orders tab in the same store. Checkout shows paid only after server confirmation, and cash receipt leaves fulfillment separate. All 19 dashboard tests, the production build and a mocked browser check passed. Authenticated HTTP and database verification remain open. [Testing](TESTING.md)

Next action: enforce recorded cash before cash-order completion and align cashier completion permissions without granting unrelated order changes. Paid cancellation policy and invoice timing remain open.

## DEV-003 · Backend cash receipt implemented

Owner: Codex. Placement creates pending tender. The scoped cash receipt endpoint verifies the received amount against the stored payable, records only the applied amount and returns the same payment on a valid retry. Generic order updates preserve stored payment, and paid cash orders reject cancellation and deletion pending an approved reversal policy. All 70 targeted backend tests passed after correcting the stale controller status fixture. MySQL transaction behavior and authenticated checkout remain open. [Testing](TESTING.md)

Next action: wire the active dashboard POS modal to place a pending cash order, show the saved payable, and record receipt using the saved order ID. Reuse the ID if recording fails so a retry does not place a second order. Follow with paid completion and cashier permission alignment.

## DEV-003 · Cash-first POS trace complete

Owner: Codex. Traced the active POS modal, order persistence, payment confirmation, fulfillment and invoicing. The checkout submits a paid snapshot while the server leaves the order blocked. Separate completion and invoice generation currently lack settlement checks. The seeded cashier role has `payment.create` and lacks the `order.update` permission required by completion. Source and test files were untouched. The targeted backend run passed 56 of 57 tests, with the known status-controller fixture failure. All nine dashboard tests passed. [Testing](TESTING.md)

Next action: start the backend cash slice. Make placement create pending cash state, record confirmed receipt in a distinct store-scoped action using the stored order and payable, and preserve that payment state against generic updates. Add retry and invalid-state regressions. Then wire the checkout and guard completion. Paid cancellation, cashier permission alignment and DEV-005 invoicing remain open.

## DEV-002 · Business and store write permissions implemented

Owner: Codex. Business writes and store create, update, status and delete now check the action in the relevant business. Store creation requires an existing business, edits preserve existing ownership, and the active dashboard form displays ownership as read-only on edit. All 96 targeted backend tests and nine dashboard tests passed. The dashboard production build passed. Authenticated two-business verification, legacy grants and seeded manager policy remain open. [Testing](TESTING.md)

Next action: start DEV-003 by tracing the live POS cash confirmation and order completion paths. Carry authenticated onboarding verification forward under DEV-008.

## DEV-002 · Employee and membership write permissions implemented

Owner: Codex. Employee and membership writes check the action permission in the relevant business, and employee transfers check both businesses before changing the record. Creation and email preflight share the target check. Soft deletion checks `user.delete` and ordinary deactivation checks `user.update`. Platform owner provisioning uses the same employee create path and account-derived unrestricted authority. All 94 targeted backend tests passed. Authenticated two-business tests, legacy account grant policy and the seeded manager permission decision remain open. [Testing](TESTING.md)

Next action: add target-business action checks for business and store writes. Confirm required business ownership for store creation and whether a normal store update may change ownership.

## DEV-002 · Target authorization review complete

Owner: Codex. Reviewed business, store, employee and membership writes. Several paths check action permission in the request context and target access independently. Employee email provisioning already evaluates its action in the destination business. Recorded the implementation boundary and ran 87 passing existing unit tests. This slice changed shared context only. [Backend assessment](BACKEND_ASSESSMENT.md#dev-002--permissions-on-onboarding-write-targets) · [Testing](TESTING.md)

Next action: enforce target-business action permissions for employee and membership writes, including both ends of an employee transfer. Use account-derived unrestricted scope for platform bypass, preserve role delegation and store checks, and cover denied and allowed targets. Business and store writes are the subsequent slice.

## DEV-002 · Request workspace validation implemented

Owner: Codex. The resolver rejects mismatched workspace headers and derives the owning business from a store-only selection. Scoped store access and membership permissions are checked in that business. The dashboard clears conflicting selections, refreshes context on workspace changes and recovers from a rejected saved selection at startup. 101 targeted backend tests, nine dashboard tests, the dashboard build and a mocked headless browser check passed. Authenticated two-business verification remains open. [Testing](TESTING.md)

Next action: trace whether tenant-specific write endpoints check permissions against the actual target when headers are absent or select another business. Keep the existing account-level grants and seeded manager permission decisions open.

## DEV-002 · Dashboard employee cache isolation implemented

Owner: Codex. Dashboard employee lists now use in-memory request state tied to the signed-in account, active business and store, and requested list. Prior records are hidden immediately on scope change and late responses are ignored. Login startup and logout remove old employee storage entries. The employee page clears open forms and history on workspace changes. Both hook paths use the same implementation. Production build, all six Vitest tests, and an isolated headless browser check with mocked employee responses passed. An authenticated two-account check against the backend remains pending. [Testing](TESTING.md)

Next action: validate active business/store pairs supplied through request headers and review server-side permission attribution for those requests. Keep the seeded manager delegation policy decision open.

## DEV-002 · Role delegation and provisioning implemented

Owner: Codex. Added destination-business delegation checks to employee and membership assignments, transfers that retain roles, and reactivations. Email provisioning authorizes before account lookup or creation, shares a transaction with the membership write and sends the invite after commit. All 65 targeted backend tests passed. HTTP authorization, database rollback and mail delivery remain open. [Testing](TESTING.md)

Policy dependency: the seeded `STORE_MANAGER` role includes permissions that `BUSINESS_OWNER` lacks, including `payment.refund`. Under the implemented permission ceiling, an owner with the seeded role alone cannot grant that manager role. A platform admin can grant it. Confirm the cash-first manager permission set before enabling owner delegation of this role. [Backend assessment](BACKEND_ASSESSMENT.md)

Next action: isolate the dashboard employee cache across account changes, workspace changes and logout. Request header pairing remains open.

## DEV-002 · Assignment ownership implemented

Owner: Codex. Added store/business pairing checks to membership and employee assignment writes and validated retained store scopes on transfer before mutating the membership. Changed StoreRepository, EmployeeService, MembershipService and their two service test classes. Existing DEV-002 edits were preserved. All 54 targeted backend tests passed. No frontend files changed in this slice. See [testing](TESTING.md).

Next action: address employee role delegation on create/update and check authorization before account or invite side effects. Request-scope header pairing and dashboard employee cache isolation remain open.

## DEV-002 · Onboarding authorization implemented

Owner: Codex. Removed full payload logs from the business mapper, client and form page, and removed or replaced raw write-error console logs in three business pages. Dashboard baseline `906ccf724de91f6e762a773d05e9683f55ea70ea` plus five unstaged files under `src/features/business`. No backend changes. Production build, two configured tests and diff checks passed. Browser console verification is still open. Updated the roadmap, status, gap analysis, frontend assessment, testing and manifest.

Source review confirmed the business create guard is commented out and account-level BUSINESS_OWNER permissions are merged even when the server scopes memberships to one business. Proposed implementation is platform-admin creation and membership-scoped owner provisioning for new businesses. Existing global grants need a separate decision. This review made no application changes and ran no new tests. [Backend review](BACKEND_ASSESSMENT.md)

Implementation: business creation now requires unrestricted platform-admin scope and the create permission. The dashboard create controls use the server's unrestricted flag. New owner provisioning writes the role through the membership. Existing global grants were untouched. Two focused regressions passed. The backend run passed 75 of 76 tests with an unrelated business-type permission catalog failure. The dashboard build and 2 tests passed. Browser owner login and database rollback are pending. [Testing](TESTING.md)

Next action: enforce paired store/business ownership and review employee role delegation and workspace data isolation.

## DEV-001 · Cash-first scope approved

Owner approved cash-first product scope and role boundaries. Recorded the 13 capability IDs with their launch sub-scopes, deferred gateway payments and provider refunds, and aligned the roadmap with the cash-only release gate. Both application checkouts were clean. Application code/configuration was unchanged and no tests were run.

The paired verification environment remains unconfirmed. Backend CI has a MySQL 8 service that can anchor isolated verification under DEV-008. Next implementation action after approval: begin DEV-002 with isolated removal of password-bearing business request logs. [Approved scope](MVP_SCOPE.md) · [Roadmap](DEVELOPMENT_ROADMAP.md)

## ASSESS-701 · Readiness and roadmap complete

Owner: Codex. Consolidated findings across 21 mapped capabilities, prior test runs, and the CI/staging workflow definitions at clean ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` and dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea`. Created the development roadmap and updated project status, plan, progress, manifest and index. No new application tests ran. Application source and configuration were unchanged.

Open decisions: MVP scope, tenant/role policy, tender and fulfillment, invoice timing, and test environment. Production release approval remains pending.

Next action: obtain approval for DEV-001 to confirm MVP and verification scope. The isolated credential-log removal under DEV-002 can begin independently once approved.

## ASSESS-601 · Capability mapping complete

Owner: Codex. Mapped checkout, discounts, tender, order lifecycle and invoices to stable IDs POS-001 through POS-005 at clean dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` and ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd`. Created feature coverage, API/UI mapping, gap analysis and technical debt. Updated the plan, index, progress, manifest, status and handover. Changes were limited to documentation.

Checks: reconciled source and previous test evidence. No new application tests ran. Open decisions cover cash and gateway tender, fulfillment and invoicing. Live scoped order verification remains pending.

Onboarding checkpoint: mapped ONB-001 through ONB-004 and added related gaps and technical debt. Both application revisions match the preceding POS checkpoint. Outstanding decisions cover creator authorization, owner role, employee delegation and workspace scope. No new application tests ran. Application files were unchanged.

Catalog checkpoint: mapped CAT-001 through CAT-004 and added contract, stock consistency and promotion coverage gaps and debt. Both application revisions match the prior checkpoints. No new application tests ran. Application files were unchanged.

Customer and booking checkpoint: mapped CUS-001/CUS-002 and BKG-001/BKG-002, including business-only customer scope, inline versus linked addresses, scheduling and order linkage. Added acceptance checks, gaps and technical debt. Both application revisions match the prior checkpoints. No new application tests ran. Application files were unchanged.

Account and permissions checkpoint: mapped IAM-001 through IAM-004 and reconciled the scope of 21 capabilities. Account/role update contracts and recovery completion remain open. Updated the four mapping documents, plan, progress, status and handover. Both application revisions match the prior checkpoints. No new application tests ran. Application files were unchanged.

Next action after approval: claim ASSESS-701, consolidate readiness evidence and create a prioritized development roadmap. Mark the scope and verification limits explicitly. Do not assign a completion percentage until an authoritative MVP denominator exists.

## ASSESS-501 · Frontend assessment complete

Owner: Codex. Reviewed login, session context, route guards and store detail requests at clean dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea`. Updated the frontend assessment, index, plan, progress, manifest, status, testing and handover. The production bundle and two configured tests passed. The separate type check failed on legacy offers JSX, and browser verification remains open. App files were unchanged.

Onboarding checkpoint: traced the active business/store forms, workspace selector and employee assignment/history screens at the same clean revision. Recorded sensitive payload logging, workspace refresh limits and employee cache isolation as follow-ups. This slice was source-only. Updated assessment, plan, progress, manifest, status, testing and handover. Application files were unchanged.

Catalog checkpoint: recorded master catalog and store offerings, lots and pricing, packages, and the live promotions page and mock store tab at the same clean revision. Contract gaps and browser verification remain open. Updated assessment, plan, progress, manifest, status, testing and handover. Application files were unchanged.

POS checkpoint: documented the active modal, discount resolution, order lifecycle, provider-payment gaps, refund lookup and invoice contracts at the same clean revision. Both targeted tests passed. Browser checkout and provider settlement remain open. Updated assessment, plan, progress, manifest, status, testing and handover. Application files were unchanged.

Closeout: traced customer and booking screens, home, profile and administration paths and reconciled the active route inventory. Recorded missing scope on customer creation, booking action and scheduling gaps, and the user role/permission save contract mismatch. This slice was source-only. Updated assessment, plan, progress, manifest, status, testing and handover. Application files were unchanged.

Next action after approval: claim ASSESS-601 and map a scoped POS order from UI action through backend request, authorization, persistence and visible result. Use the existing backend and frontend assessment evidence.

## ASSESS-402 · Backend assessment complete

Owner: Codex. Baseline: clean ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd`. Recorded order creation and pricing, promotion administration, preview, evaluation and redemption in the [backend assessment](BACKEND_ASSESSMENT.md). Updated the plan, progress, manifest, project status, test record and this handover. Checkout source and existing tests were unchanged.

Targeted run: 42 passed, one failed. The controller status test still stubs the former delegation, so it receives null data. Open verification includes tenant ownership, preview parity, redemption concurrency and order update behavior. See [testing](TESTING.md).

POS inventory checkpoint: traced allocation, lot and aggregate updates, and order terminal transitions at the same clean revision. 49 targeted unit tests passed. Database rollback, expiration eligibility, concurrent reservations and terminal transitions, and fresh schema provisioning remain open. The docs and manifest were updated. Application sources and tests were unchanged.

Payment/invoicing checkpoint: documented provider initiation, callback/webhook and local confirmation boundaries, order payment synchronization, refund and invoice creation at the same clean revision. The targeted run passed 45 tests. Open checks include settlement evidence, retry/ordering consistency and invoice concurrency. Updated assessment, plan, progress, manifest, status, testing and handover. Application sources and tests were unchanged.

Membership and employee checkpoint: documented provisioning, role and store assignment, transfers, rehire, deactivation and history at the same clean revision. 46 targeted tests passed. Open checks include delegation, store ownership, lifecycle consistency and partial failures. Updated assessment, plan, progress, manifest, status, testing and handover. Application sources and tests were unchanged.

Customer and address checkpoint: documented customer store/business linkage, loyalty scope, address ownership, validation and geographic searches at the same clean revision. All 44 discovered tests passed. The address controller test source is empty. Open checks include ownership consistency and authorization wiring. Updated assessment, plan, progress, manifest, status, testing and handover. Application sources and tests were unchanged.

Booking checkpoint: documented standalone booking, nested order-item mapping, scope and lifecycle findings at the same clean revision. No dedicated booking tests were found. The adjacent run had 206 passes and one order-item fixture error. Updated assessment, plan, progress, manifest, status, testing and handover. Application sources and tests were unchanged.

Catalog checkpoint: documented taxonomy, catalog ownership, assignment, packages and price history at the same clean revision. 61 of 63 tests passed. Both non-passing tests are in the store-offered service suite. Cache authorization, concurrent assignments and checkout consistency remain open. Updated assessment, plan, progress, manifest, status, testing and handover. Application sources and tests were unchanged.

Business and store onboarding checkpoint: documented owner provisioning, business/store writes, validation, and separate media handling at the same clean revision. All 22 targeted tests passed. Open checks include business creation permission, global versus tenant owner role, store/business linkage and transactional rollback. Updated assessment, plan, progress, manifest, status, testing and handover. Application sources and tests were unchanged.

User administration checkpoint: documented global account mutations, role/permission management, and session and password lifecycle at the same clean revision. All 71 targeted tests passed. Delegation, concurrent token handling and end-to-end authorization remain open. Updated assessment, plan, progress, manifest, status, testing and handover. Application sources and tests were unchanged.

Standalone contracts checkpoint: documented order items, admin-only child records, payment callback and manual lot/inventory operations at the same clean revision. The targeted run passed 37 of 38 tests. The failing lot controller fixture lacks a current-user dependency. Updated assessment, plan, progress, manifest, status, testing and handover. Application sources and tests were unchanged.

Next action after approval: claim ASSESS-501, refresh the dashboard baseline and trace login and the first scoped route from MasterPage through the active HTTP client.

## ASSESS-401 · Assessment complete

Owner: Codex. Traced identity, permission checks, tenant predicates, and exception handling for representative business and store reads at ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd`. The backend checkout was clean and app source, schema, contracts and tests were unchanged. Updated the backend assessment, index, analysis plan and progress, manifest, project status, testing and this handover.

38 targeted unit tests passed. [Testing](TESTING.md) records the command and the JVM attachment workaround. Open issues include intended permission attribution across memberships, consistency of paired scope selections, and end-to-end verification. See the [backend assessment](BACKEND_ASSESSMENT.md).

Next action after approval of `ASSESS-402`: refresh the backend Git state and trace order pricing through the promotion evaluator, carrying forward the access-control findings wherever relevant.

## CTX-001 · Initialization complete

- Owner: Codex initialization session. Objective: inventory the workspace and establish shared context for future assistant sessions.
- Completed: discovered three Git roots, recorded working-tree boundaries, initialized context and installed the six workspace-root adapters.
- Files created: all files in this directory, root `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.cursor/rules/craftline-context.mdc` and `.windsurf/rules/craftline-context.md`. Preserved the existing assessment report, Cursor plan and backend AI reference.
- Decisions: the workspace root owns the shared context. Each application checkout retains an independent baseline. No application implementation was authorized.
- Checks: Git status and HEAD inventory across the three roots, manifest parsing and path/task reference checks, local context link and adapter reference checks. Application tests and adapter startup checks were outside initialization.
- Open issues: obtain authoritative MVP criteria, confirm intended paired application revisions and identify a safe verification environment. Behavioral analysis and implementation remain pending.
- Blocker: phase 4 requires owner approval.
- Next exact action after approval: claim `ASSESS-401` from the [analysis plan](ANALYSIS_PLAN.md), compare current ClappN changes to its [baseline](CONTEXT_MANIFEST.json), then trace an active business/store read from controller through authorization and tenant-scoped persistence.
