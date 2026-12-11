# Testing

## DEV-004 · Hosted dashboard CI evidence

Reviewed `clapp-dashboard/.github/workflows/ci.yml` at dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea`. The Ubuntu job uses Node 20 and runs `npm ci`, `npm run lint --if-present`, `npm test`, and `npm run build`. Type-checking is a separate local check. GitHub Actions could not be inspected without repository access. The passing local checks from the previous entry cover pending dashboard edits. A hosted run containing those edits remains unverified.

## DEV-004 · Dashboard lint clean

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `npm run lint` passed with zero errors and zero warnings. Changes stabilized effect dependencies, moved side effects out of render, preserved in-progress modal edits, and moved shared hooks and constants out of Fast Refresh component modules. `npm run typecheck`, `npm test` (39 tests), and `npm run build` passed. Live workflows, interactive Fast Refresh, and CI remain unverified.

## DEV-004 · Dashboard lint passes

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `npm run lint` passed with zero errors and 29 warnings. The remaining warnings concern hook dependencies (21) and Fast Refresh exports (8). `npm run typecheck`, `npm test` (39 tests), and `npm run build` passed. A focused check verified privilege label capitalization. CI and live workflows remain unverified.

## DEV-004 · Remaining dashboard unused-variable findings cleared

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `eslint src -f json` found zero unused-variable and hook-order findings. Full lint remains failing with seven errors and 29 warnings, down from 45 errors. `npm run typecheck`, `npm test` (39 tests), and `npm run build` passed. Live workflows remain unverified.

## DEV-004 · Showcase, dashboard, and shared component unused bindings

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `eslint src -f json` reported zero unused-variable findings under `src/features/showcase`, `src/features/dashboard`, `src/components`, and `src/common/components`. The shared `CardData` interface now has explicit type imports in the list components and the business data model. Dashboard lint reported 45 errors and 29 warnings, down from 92 errors, with zero hook-order errors. `npm run typecheck`, `npm test` (39 tests), and `npm run build` passed. Live workflows remain unverified.

## DEV-004 · Coupons, offers, packages, lots, and brands unused bindings

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `eslint src -f json` reported zero unused-variable findings under `src/features/{coupons,offers,packages,lots,brands}`. Dashboard lint reported 92 errors and 29 warnings, down from 115 errors, with zero hook-order errors. `npm run typecheck`, `npm test` (39 tests), and `npm run build` passed. Live workflows remain unverified.

## DEV-004 · User and employee management, approvals, and customers unused bindings

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `eslint src -f json` found zero unused-variable findings under `src/features/{userManagement,users,employeeManagement,approvals,customers}`. Dashboard lint reported 115 errors and 29 warnings, down from 123 errors, with zero hook-order errors. `npm run typecheck`, `npm test` (39 tests), and `npm run build` passed. Live management workflows were outside this verification.

## DEV-004 · POS, orders, and invoices unused imports and variables

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `eslint src --format json` found zero unused-variable errors under `src/features/pos`, `src/features/orders`, and `src/features/invoices`. Dashboard lint reported 123 errors and 29 warnings, down from 186 errors, with zero hook-order errors. `npm run typecheck`, `npm test` (39 tests, including 13 cash receipt tests), and `npm run build` passed. Live checkout and invoice workflows remain unverified.

## DEV-004 · Business and store unused imports and variables

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `eslint src --format json` found zero unused-variable errors in the nine reviewed business and store page, form, filter, and table files. Full lint exited 1 with 186 errors and 29 warnings, down from 227 errors. Type-check, all 39 tests, and the production build passed. Live business and store workflows remain unverified.

## DEV-004 · Catalog page unused imports and variables

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `eslint src --format json` reported zero unused-variable findings across 12 catalog page files and zero hook-order errors overall. The full run exited 1 with 227 errors and 29 warnings, down from 279 errors. Type-check, all 39 tests, and the production build passed. Live catalog behavior remains unverified.

## DEV-004 · Remaining dashboard hook-order errors

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `eslint src --format json` reported zero React hook-order errors, down from 17. Full lint still exited 1 with 279 errors and 29 warnings. Type-check, all 39 tests, and the production build passed. Live route and search behavior remain unverified.

## DEV-004 · Approval and user management hook order

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `eslint src --format json` found zero hook-order errors in `ApprovalRequestsPage.tsx` and `UserManagementPage.tsx`, down from 20 combined. The full run exited 1 with 297 errors and 29 warnings, including 17 hook-order errors. Type-check, all 39 tests, and the production build passed. Permission-gated mounting was checked in source. Live route access remains unverified.

## DEV-004 · Coupon and offer management hook order

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `eslint src --format json` found zero hook-order errors in `CouponManagementPage.tsx` and `OfferManagementPage.tsx`, down from 28 combined. The full run exited 1 with 317 errors and 29 warnings, including 37 hook-order errors. Type-check, all 39 tests, and the production build passed. Permission-gated mounting was checked in source. Live promotion management remains unverified.

## DEV-004 · Category and store list hook order

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `eslint src --format json` found zero hook-order errors in `CategoryManagementPage.tsx` and `StoreListPage.tsx`, down from 33 combined. The full run exited 1 with 345 errors and 29 warnings, including 65 hook-order errors. Type-check, all 39 tests, and the production build passed. Permission-gated mounting was verified in source. Live route access remains unverified.

## DEV-004 · Master catalog hook order

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `eslint src --format json` found zero hook-order errors in `ProductManagementPage.tsx` and `ServiceManagementPageNew.tsx`, down from 41 combined. The full lint run exited 1 with 378 errors and 29 warnings, including 98 hook-order errors. `npm.cmd run typecheck`, all 39 tests, and `npm.cmd run build` passed. Permission-gated mounting was checked in source. Live route access remains unverified.

## DEV-004 · Store offering hook order

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `eslint src --format json` found zero hook-order errors in both store offering pages, down from 64 combined. The full lint run exited 1 with 419 errors and 29 warnings, including 139 hook-order errors elsewhere. `npm.cmd run typecheck`, `npm.cmd test` (39 tests), and `npm.cmd run build` passed. The permission-gated mounting behavior was checked in source. Live route access remains unverified.

## DEV-004 · TypeScript-aware ESLint · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `npm.cmd run lint --if-present -- --format json` exited 1 with 483 errors and 29 warnings across 438 scanned files and zero fatal parse findings. The largest groups were 273 TypeScript unused variable errors and 203 React hook-order errors. Store offered product and service pages account for 36 and 28 hook-order errors respectively. `eslint --print-config src/App.tsx` confirmed the TypeScript parser. `npm.cmd run typecheck` and all 39 tests passed. The CI workflow definition is unchanged and hosted CI was not run.

## DEV-004 · Dashboard CI lint baseline · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `npm.cmd run lint --if-present` exited 1 with 377 errors and two warnings. The JSON report counted 376 fatal parse errors. `eslint --print-config src/App.tsx` confirmed Espree. An in-memory override using the installed TypeScript parser with the existing rules parsed all 438 files and reported 1,318 errors and 29 warnings. Largest groups were 636 `no-unused-vars`, 472 `no-undef`, and 203 `react-hooks/rules-of-hooks` findings. The override changed only the parser, so these counts are diagnostic and include findings from the existing JavaScript rules.

The dashboard workflow runs `npm ci`, lint, tests, and build on Ubuntu with Node 20. It does not invoke `npm run typecheck`. The lint reproduction used Windows with Node 24.14.1 and npm 11.11.0. Hosted CI and a clean install were not run in this checkpoint.

## DEV-004 · Dashboard type-check passing · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `npm.cmd run typecheck` exited successfully with zero diagnostics using the root TypeScript configuration. It excludes the unused deprecated routers and two retired business pages. `npm.cmd test` passed 39 tests across ten files, and `npm.cmd run build` succeeded with Browserslist data age and bundle size warnings. Live package, inventory, and business writes, the CI lint step, and staging remain unverified.

## DEV-004 · Store and business-store filter types · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in the store feature, `StoreOrders.tsx`, and `BusinessStoreFilter.tsx`. The dashboard total fell from 20 across 11 files to 13 across seven files. All 39 configured tests and the production build passed. Live store saves, order data, and order actions remain unverified.

## DEV-004 · Product and service catalog payloads · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in product and service catalog files. The dashboard total fell from 26 across 14 files to 20 across 11 files. All 39 configured tests and the production build passed. Live catalog saves and status changes remain unverified.

## DEV-004 · User and employee management types · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in user and employee management. The dashboard total fell from 37 across 19 files to 26 across 14 files. All 39 configured tests and the production build passed. Live user and employee management actions remain unverified.

## DEV-004 · Route role and permission types · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in `MasterPage`, `ProtectedRoute`, the role and permission definitions, and the RBAC examples. The dashboard total fell from 43 across 23 files to 37 across 19 files. All 39 configured tests and the production build passed. Live sign-in and role-dependent route access remain unverified.

## DEV-004 · Shared hook and component types · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in the shared hook and component exports, `core.tsx`, and `AccessControl.tsx`. The dashboard total fell from 52 across 27 files to 43 across 23 files. All 39 configured tests and the production build passed.

## DEV-004 · Feature exports · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in feature `index.ts` files. The dashboard total fell from 101 across 43 files to 52 across 27 files. All 39 configured tests passed and the production build succeeded.

## DEV-004 · Coupon, offer, and package row types · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in `CouponRow.tsx`, `OfferRow.tsx`, and `PackageRow.tsx`, down from six in each. The dashboard total fell from 119 diagnostics across 46 files to 101 across 43 files. All 39 configured tests and the production build passed. Live promotion management remains unverified.

## DEV-004 · Legacy business page scope · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, confirmed that both legacy business pages are absent from the root files listed by `tsc --showConfig` for `tsconfig.json` and `tsconfig.app.json`. The root `tsc --noEmit --pretty false` dropped from 139 diagnostics across 48 files to 119 across 46 files. All 39 configured tests passed, including the active business onboarding test, and the production build succeeded.

## DEV-004 · Category service types · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in `src/features/categories` and `SystemAdminDashboard.tsx`. The dashboard total fell from 153 across 50 files to 139 across 48 files. All 39 configured tests and the production build passed. Live category operations remain unverified.

## DEV-004 · Store offered service types · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in `src/features/storeOfferedService` and 153 across 50 files overall. All 39 configured tests and the production build passed.

On ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` plus pending edits, `mvnw.cmd '-Dtest=StoreOfferedServiceDTOMapperTest,StoreOfferedServiceControllerTest,ServicesOfferedByStoreServiceImplTest' test` passed all six tests with the cached Byte Buddy agent. The regression test verifies zero-valued prices, currency IDs, and absent prices. Live catalog pricing remains unverified.

## DEV-004 · Card and Modal tests · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `npm.cmd test` passed 39 tests in 10 files, including two Card tests and three Modal tests. `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in both migrated files and 173 across 55 files overall. `npm.cmd run build` succeeded.

## DEV-004 · Business directory onboarding test · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `npm.cmd test` passed all 34 tests, including the migrated `src/features/business/pages/BusinessListPage.test.tsx` test. It exercises the active modal with mocked hooks, verifies submission is disabled for missing owner details and a short password, and asserts the create payload and list refresh. The root TypeScript check reports 190 diagnostics across 57 files and zero in the migrated test and modal component. `npm.cmd run build` succeeded. Live onboarding and owner email validation remain unverified.

## DEV-004 · Report tests · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `npm.cmd test` passed all 33 configured tests, including eight report service and hook tests. The report service uses fixtures. `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in the report test and service files, with 202 diagnostics across 58 files overall. `npm.cmd run build` succeeded.

## DEV-004 · Deprecated router scope · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, confirmed that the unused `src/deprecated/routes/AppRoutes.tsx` is absent from `tsc --showConfig` root files for `tsconfig.json` and `tsconfig.app.json`. The root `tsc --noEmit --pretty false` run fell from 264 diagnostics across 61 files to 235 across 60 files. All 25 configured tests passed and the production build succeeded.

## DEV-004 · Privileges page types · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in `src/features/userManagement/pages/PrivilegesPage.tsx`. The dashboard count fell from 288 across 62 files to 264 across 61 files. All 25 configured tests and the production build passed. Live role selection and permission writes remain unverified.

## DEV-004 · Remaining POS types · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in `src/features/pos`. The dashboard total fell from 306 across 66 files to 288 across 62 files. All 25 configured tests passed and `npm.cmd run build` succeeded. Live delivery, order history, and online payment flows remain unverified.

## DEV-004 · Active POS cart and order types · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `node_modules/.bin/tsc.cmd --noEmit --pretty false` reduced the baseline from 324 diagnostics across 73 files to 306 across 66 files. The active cart, order list, order details, and their hooks report zero diagnostics. All 25 configured tests passed, including 13 cash receipt tests, and `npm.cmd run build` succeeded with Browserslist data age and bundle size warnings. Live payment and checkout remain unverified.

## DEV-004 · POS page types · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in both POS checkout page files. The dashboard total fell from 337 across 74 files to 324 across 73 files. `npm.cmd test` passed all 25 configured tests, including 13 cash receipt tests. `npm.cmd run build` succeeded with Browserslist data age and bundle size warnings. Live cash checkout remains unverified.

## DEV-004 · Store offered product types · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `node_modules/.bin/tsc.cmd --noEmit --pretty false` reported zero diagnostics in `src/features/storeOfferedProduct`. The overall count fell from 401 across 79 files to 337 across 74 files. `npm.cmd test` passed all 25 configured tests, and `npm.cmd run build` succeeded with Browserslist data age and bundle size warnings. Live catalog and lot workflows remain unverified.

## DEV-004 · Dashboard type-check after JSX repair · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, ran `node_modules/.bin/tsc.cmd --noEmit --pretty false` from the dashboard checkout after removing the unmatched closing tag in `src/features/offers/pages/OfferManagementPage.tsx`. The compiler exited with code 2 and reported 401 type diagnostics across 79 files with zero syntax diagnostics. Store offered product views account for 60, the deprecated router and report tests each account for 29, and the privileges page accounts for 24. This checkpoint verified compilation only.

## DEV-004 · Backend unit suite passing · 2026-12-11

Ran `mvnw.cmd '-Dtest=*Test,!OrderServiceIntegrationTest' test` with the cached Byte Buddy agent after aligning the store offering save and delete fixtures, product lot actor fixture, and order item admin fixture. The RBAC seed catalog now includes `businesstype.create`, `businesstype.update`, and `businesstype.delete`.

Maven reported 757 tests run, zero failures, zero errors, and zero skipped. Spring context, MySQL, and staging checks remain pending.

## DEV-004 · Local verification baseline · 2026-12-11

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, ran the installed `tsc --noEmit --pretty false` against the root configuration. It reported six syntax diagnostics in `OfferManagementPage.tsx`. The page is referenced by the deprecated router. Removing the extra `</div>` after the offers table in an in-memory compiler host left zero syntax diagnostics and exposed 401 semantic diagnostics across 79 files. The largest clusters included store offered product views, the deprecated router, report tests and the privileges page. No source was edited for the diagnostic run.

On ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` plus pending edits, ran `mvnw.cmd '-Dtest=*Test,!OrderServiceIntegrationTest' test` with the cached Byte Buddy agent. 752 of 757 passed, with two failures and three errors. This selection covered the unit classes and omitted Spring context, MySQL and staging checks.

- `RbacSeedDataConsistencyTest.everyControllerRequirePermissionExistsInCatalog` reports absent `businesstype.create`, `businesstype.delete` and `businesstype.update`.
- `ServicesOfferedByStoreServiceImplTest` expects an obsolete delete repository method and supplies a save fixture without a business service ID.
- `ProductLotControllerTest.recordAndListTransactions` lacks a security context service fixture.
- `OrderItemServiceImplTest.addUpdateDelete` supplies an order item without a store-scoped order.

## DEV-005 · Authenticated invoice PDF download · 2026-12-10

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `npm.cmd test` passed all 25 tests and `npm.cmd run build` passed. The invoice tests use the real Axios client and a mocked adapter to check base URL, blob handling, retained workspace headers on a 401 retry, rejection of a 403 or HTML response, and object URL cleanup.

A headless Edge fixture used the same client with a mocked transport. It verified the 401, refresh and retry sequence and checked the exact PDF bytes and filename passed to the download link. The sandbox denied browser access to the loopback fixture server and the headless run did not produce a verified disk file. Live download against the paired deployment remains open under DEV-008.

## DEV-005 · Cancellation and invoice timing · 2026-12-10

On ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` plus pending DEV-002, DEV-003 and DEV-005 edits, ran Maven `test` with `-Dtest=InvoiceServiceImplUnitTest,InvoiceServiceImplIdorTest,InvoiceControllerTest,InvoicePdfServiceTest,OrderControllerTest,OrderServiceImplTest,OrderServiceImplIdorTest,BusinessActionAuthorizationTest` and the cached Byte Buddy agent. All 74 passed. The run covers paid and incomplete orders, completed and underpaid orders, reuse of an existing invoice, and store denial.

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending edits, `npm.cmd test` passed all 22 tests and `npm.cmd run build` passed. A temporary headless Edge fixture mounted the actual order details screen with mocked API responses. It checked the cancellation prompt and acknowledgement, restricted actions on paid cash orders, refusal to offer invoice generation before payment and completion, immediate rendering of the returned invoice and the invoice ID passed to the download handler. Live HTTP, PDF downloading and MySQL behavior remain unverified.

## DEV-003 · Paid cash completion · 2026-12-10

On ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` plus pending DEV-002 and DEV-003 edits, ran Maven `test` with `-Dtest=OrderControllerTest,OrderServiceImplTest,OrderServiceImplIdorTest,PaymentServiceImplTest,PaymentControllerIdorTest,InvoiceServiceImplUnitTest,InvoiceServiceImplIdorTest,BusinessActionAuthorizationTest,RbacSeedDataConsistencyTest#everySeededRolePermissionExistsInPermissionCatalog+operationalRolesCoverCorePosPermissions` and the cached Byte Buddy agent. All 77 passed. Coverage includes pending and underpaid cash before fulfillment, retry without a second inventory pass, denial without target-business authority, narrow permission denial for noncash orders, and catalog checks for the cashier grant. The unrelated controller catalog check for missing `businesstype.*` was outside this run.

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending DEV-002 and DEV-003 edits, `npm.cmd test` passed all 20 tests and `npm.cmd run build` passed. A headless Edge fixture mounted the real POS order list with mocked permission and order data. It verified the paid in-store completion button for a cashier, permission gating and removal of the action once completion is shown. Authenticated HTTP and database concurrency remain unverified.

## DEV-003 · POS cash checkout wiring · 2026-12-10

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending DEV-002 and DEV-003 edits, `npm.cmd test` passed all 19 tests and `npm.cmd run build` passed with existing bundle size and browser-data warnings. Added checks for money parsing into minor units and eligibility to resume pending cash.

A temporary esbuild fixture in headless Microsoft Edge mounted the real cash modal and POS order list with mocked responses. It verified a single pending placement across repeated clicks, a saved payable different from the estimate, rejection of insufficient cash, repeated receipt failures without replacing the order, resumption after dismissing the modal, and confirmed payment with correct change. The backend and database were not used for this check.

## DEV-003 · Backend cash receipt · 2026-12-10

On ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` plus pending DEV-002 and DEV-003 edits, ran Maven `test` with `-Dtest=OrderControllerTest,OrderServiceImplTest,OrderServiceImplIdorTest,PaymentServiceImplTest,PaymentControllerIdorTest,InvoiceServiceImplUnitTest,InvoiceServiceImplIdorTest,BusinessActionAuthorizationTest` and the cached Byte Buddy agent. All 70 passed. Coverage includes pending placement, scope denial, insufficient cash, minor-unit rounding, retry, terminal-state rejection, generic write protection and gateway initiation denial for cash orders. The stale order-status controller fixture now stubs the method actually invoked.

The run used unit fixtures. Authenticated HTTP, persisted receipt concurrency on MySQL and end-to-end POS verification remain pending.

## DEV-003 · Cash-first POS trace · 2026-12-10

On ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` plus the existing DEV-002 edits, ran Maven `test` with `-Dtest=OrderControllerTest,OrderServiceImplTest,OrderServiceImplIdorTest,PaymentServiceImplTest,PaymentControllerIdorTest,InvoiceServiceImplUnitTest,InvoiceServiceImplIdorTest` and the cached Byte Buddy agent. 56 of 57 passed. The existing `OrderControllerTest.updateOrderStatus` fixture stubs `getOrder` and `updateOrder`, while the controller now calls `updateOrderStatus`.

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus the existing DEV-002 edits, `npm.cmd test` passed all nine tests. Those suites do not exercise the live checkout. Cash flow findings are from source reading, with the authenticated browser and database sequence still unverified.

## DEV-002 · Business and store target authorization · 2026-12-10

On ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` plus pending DEV-002 edits, ran Maven `test` with `-Dtest=BusinessActionAuthorizationTest,UserScopeResolverTest,RequirePermissionAspectTest,SecurityContextServiceScopeTest,BusinessEntityControllerTest,BusinessEntityServiceImplTest,StoreControllerTest,StoreServiceImplTest,EmployeeServiceTest,MembershipServiceTest` and the cached Byte Buddy agent. All 96 passed. Tests cover business update denial, creation against an existing authorized business, preservation of omitted store ownership, reassignment rejection and store delete denial.

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus pending DEV-002 edits, `npm.cmd test` passed all nine tests and `npm.cmd run build` passed. The store edit form was checked in source and built. Authenticated browser and database verification remain pending.

## DEV-002 · Employee and membership target authorization · 2026-12-10

On ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` plus pending DEV-002 edits, ran Maven `test` with `-Dtest=BusinessActionAuthorizationTest,UserScopeResolverTest,RequirePermissionAspectTest,SecurityContextServiceScopeTest,MembershipRoleDelegationTest,EmployeeControllerTest,EmployeeServiceTest,MembershipServiceTest,MembershipHistoryServiceTest,BusinessEntityControllerTest,BusinessEntityServiceImplTest` and the cached Byte Buddy agent. All 94 passed. Coverage includes target authorization with absent or different workspace selections, platform bypass, an existing-user create denial, both employee transfer checks, soft deletion and membership lifecycle permission wiring. Authenticated verification against a database remains pending.

## DEV-002 · Onboarding write authorization review · 2026-12-10

On ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` plus the existing DEV-002 edits, ran Maven `test` with `-Dtest=UserScopeResolverTest,RequirePermissionAspectTest,SecurityContextServiceScopeTest,BusinessEntityControllerTest,BusinessEntityServiceImplTest,StoreControllerTest,StoreServiceImplTest,EmployeeControllerTest,EmployeeServiceTest,MembershipServiceTest` and the cached Byte Buddy agent. All 87 passed. These suites test the existing guard and service behavior. The target-business permission findings come from source reading, with authenticated integration and runtime behavior still unverified.

## DEV-002 · Workspace request headers · 2026-12-10

On ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` plus the pending DEV-002 edits, ran Maven `test` with `-Dtest=UserScopeResolverTest,UserScopeFilterTest,UserScopeContextTest,SecurityContextServiceScopeTest,RequirePermissionAspectTest,MembershipRoleDelegationTest,EmployeeControllerTest,EmployeeServiceTest,MembershipServiceTest,AuthControllerTest` and the cached Byte Buddy agent. All 101 passed. Resolver coverage includes matching headers, rejecting mismatches for both scoped and unrestricted accounts, deriving a store's business for permission checks, and denying legacy store assignments from a different business.

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus the pending DEV-002 edits, `npm.cmd test` passed all nine tests and `npm.cmd run build` passed. A temporary headless Edge fixture exercised the real auth provider with mocked context responses. It verified recovery from a rejected saved pair, workspace changes without mixed headers, rejection of late context responses, and replacement of an earlier permission set with an empty scoped set. Authenticated verification with the real filter chain and database remains pending.

## DEV-002 · Dashboard employee cache isolation · 2026-12-10

On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus accumulated DEV-002 edits, ran `npm.cmd test` and `npm.cmd run build`. All six tests passed, including legacy storage cleanup and error propagation for the three employee endpoints. The production build passed with the existing bundle size and browser data warnings.

Bundled a temporary fixture with esbuild and ran it in headless Microsoft Edge using the real React employee hooks, a controlled auth context and mocked employee requests. Verified immediate removal of displayed records on store and account switches, refetch on active scope and requested list changes, empty results on request failure despite legacy browser data, and ignored late responses after account switch and logout. Authenticated sessions against a running backend remain unverified.

## DEV-002 · Role delegation and provisioning · 2026-12-10

On ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` plus the accumulated DEV-002 edits, ran `mvnw.cmd -Dtest=EmployeeControllerTest,EmployeeServiceTest,MembershipServiceTest,MembershipHistoryServiceTest,BusinessEntityServiceImplTest,UserScopeResolverTest,MembershipRoleDelegationTest test` with the cached Byte Buddy agent in `JAVA_TOOL_OPTIONS`. All 65 passed. Regression checks cover destination-business permission limits, platform-only ownership grants, rejected provisioning without account or mail interactions, and invitation timing against a simulated commit callback. Database rollback, HTTP authorization and actual mail delivery remain pending.

## DEV-002 · Assignment ownership · 2026-12-10

On ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` plus accumulated DEV-002 edits, ran Maven `test` with `-Dtest=MembershipServiceTest,MembershipHistoryServiceTest,EmployeeServiceTest,EmployeeControllerTest,BusinessEntityServiceImplTest`, preloading cached Byte Buddy via `JAVA_TOOL_OPTIONS`. All 54 passed. Regressions cover rejecting a store outside a membership's business and rejecting an employee transfer with an invalid retained store. The repository query and HTTP behavior still need database-backed verification. The earlier RBAC seed-catalog failure was outside this run.

## DEV-002 · Business creation and owner scope · 2026-12-09

- On ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` plus the controller, provisioning service and two test edits, ran Maven `test` with `-Dtest=BusinessEntityControllerTest,BusinessEntityServiceImplTest,AuthControllerTest,UserServiceTest,UserScopeResolverTest,RbacSeedDataConsistencyTest`, preloading cached Byte Buddy via `JAVA_TOOL_OPTIONS`.
- Result: 76 executed, 75 passed, one failure. Both onboarding regressions passed. The catalog-consistency test reports `businesstype.create/delete/update` missing from the unchanged RBAC seed catalog. `business.create` is already present.
- On dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus the credential logging and create visibility edits, `npm.cmd run build` and `npm.cmd test` passed. The two tests cover discount handling. Browser owner login and database-backed verification remain open.

## DEV-002 · Business credential logging · 2026-12-09

Ran `npm.cmd run build` and `npm.cmd test` from dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` plus the five DEV-002 business file edits. The production bundle and both configured tests passed. Source inspection confirmed removal of payload and raw save-error logging on the reviewed paths. These configured tests cover discount mismatch logic. An authenticated browser console check remains pending.

- Backend evidence: Maven wrapper, Surefire and JaCoCo in `ClappN/pom.xml`, test sources under `ClappN/src/test`, GitHub Actions CI and staging smoke, and `ClappN/smoke/staging-smoke.ps1`. Examples include `PromotionEvaluatorTest`, `OrderCatalogPriceResolverTest` and `UserScopeResolverTest`.
- Frontend evidence: `clapp-dashboard/package.json` declares build, lint and Vitest scripts. The checkout contains `vitest.config.ts`, CI YAML, and tests including `discountMismatch.test.ts` and `BusinessPageNew.test.tsx`.
- Initialization verification covers repository inventory and context consistency. Application checks were not run.
- Before executing application checks, inspect profiles, services and data requirements. Routine candidates are `./mvnw.cmd test` from ClappN and `npm test`, `npm run build` and `npm run lint` from clapp-dashboard. Use a confirmed safe environment for migration, integration and staging smoke checks.
- For each check record command, directory, revision and relevant dirty scope, expected outcome, actual result and blockers. Record runtime and source-only evidence separately.

## ASSESS-401 · 2026-12-09

ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd`, clean tracked source. The Maven `test` invocation compiled main and test code but stalled after starting the first test. A no-fork retry reported a JVM attach-pipe error. The successful retry used the cached Byte Buddy agent at JVM startup and ran this command from ClappN:

```powershell
$agent = 'C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar'
$suites = 'UserScopeResolverTest,UserScopeFilterTest,SecurityContextServiceScopeTest,RequirePermissionInterceptorTest,StoreControllerTest,StoreServiceImplTest'
.\mvnw.cmd "-DargLine=-javaagent:$agent" "-Dtest=$suites" surefire:test
```

Result: 38 passed, zero failures, errors or skips. These are targeted unit tests. HTTP-to-database behavior with differentiated tenant memberships remains unverified.

## ASSESS-402 · Order pricing and promotions · 2026-12-09

Ran from clean ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd`, using the classes compiled at that revision during ASSESS-401 and the same preloaded JVM agent.

```powershell
$agent = 'C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar'
$suites = 'OrderCatalogPriceResolverTest,OrderServiceImplTest,OrderServiceImplIdorTest,OrderControllerTest,PromotionEvaluatorTest,PromotionServiceTest'
.\mvnw.cmd "-DargLine=-javaagent:$agent" "-Dtest=$suites" surefire:test
```

Result: 43 executed, 42 passed, one failed, zero errors and skips. `OrderControllerTest.updateOrderStatus` failed at line 96 because the mock stubs the previous service methods. Source and tests were unchanged.

## ASSESS-402 · POS inventory · 2026-12-09

Ran from clean ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` with the same compiled classes and preloaded Byte Buddy agent.

```powershell
$agent = 'C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar'
$suites = 'OrderServiceImplTest,OrderServiceImplIdorTest,ProductLotServiceImplTest,StoreInventoryServiceImplTest'
.\mvnw.cmd "-DargLine=-javaagent:$agent" "-Dtest=$suites" surefire:test
```

Result: 49 passed, zero failures, errors or skips. The run includes 27 order service tests rerun from the prior slice. The earlier controller test failure remains open. Allocation selection and concurrent lifecycle behavior remain unverified against persistence.

## ASSESS-402 · POS payment and invoicing · 2026-12-09

Ran from clean ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` with the same compiled classes and preloaded Byte Buddy agent.

```powershell
$agent = 'C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar'
$suites = 'PaymentServiceImplTest,PaymentControllerIdorTest,WebhookControllerTest,InvoiceServiceImplUnitTest,InvoiceServiceImplIdorTest,InvoiceControllerTest,InvoicePdfServiceTest'
.\mvnw.cmd "-DargLine=-javaagent:$agent" "-Dtest=$suites" surefire:test
```

Result: 45 passed, zero failures, errors or skips. Live provider, database concurrency and browser checks remain pending.

## ASSESS-402 · Membership and employee assignments · 2026-12-09

Ran from clean ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` with the same compiled classes and preloaded Byte Buddy agent.

```powershell
$agent = 'C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar'
$suites = 'MembershipServiceTest,MembershipHistoryServiceTest,EmployeeServiceTest,EmployeeControllerTest'
.\mvnw.cmd "-DargLine=-javaagent:$agent" "-Dtest=$suites" surefire:test
```

Result: 46 passed, zero failures, errors or skips. Database-backed authorization, audit and failure recovery remain pending.

## ASSESS-402 · Customers and addresses · 2026-12-09

Ran from clean ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` with the same compiled classes and preloaded Byte Buddy agent.

```powershell
$agent = 'C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar'
$suites = 'CustomerServiceImplTest,CustomerControllerTest,AddressServiceTest,AddressControllerTest'
.\mvnw.cmd "-DargLine=-javaagent:$agent" "-Dtest=$suites" surefire:test
```

Result: 44 passed, zero failures, errors or skips. The address controller test file is empty and provided no executable tests. HTTP-to-database authorization and ownership checks remain pending.

## ASSESS-402 · Booking lifecycle · 2026-12-09

Ran adjacent tests from clean ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` using the same compiled classes and preloaded Byte Buddy agent.

```powershell
$agent = 'C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar'
$suites = 'RolePermissionMatrixAspectTest,OrderServiceImplTest,OrderItemServiceImplTest'
.\mvnw.cmd "-DargLine=-javaagent:$agent" "-Dtest=$suites" surefire:test
```

Result: 207 executed, 206 passed, one error, zero assertion failures or skips. `OrderItemServiceImplTest.addUpdateDelete` at line 65 builds an item with no linked order and receives the service's store-scope denial. This suite does not verify the booking endpoints. Booking probes in the thorough authorization profile were not run.

## ASSESS-402 · Catalog and store offerings · 2026-12-09

Ran from clean ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` using the same compiled classes and preloaded Byte Buddy agent.

```powershell
$agent = 'C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar'
$suites = 'BusinessTypeServiceImplTest,BusinessProductServiceImplTest,BusinessServicesServiceImplTest,CategoryServiceImplTest,BrandControllerTest,ProductsOfferedByStoreServiceIdorTest,ProductsOfferedByStoreAssignValidationTest,ServicesOfferedByStoreServiceImplTest,PackagesOfferedByStoreServiceImplTest,StoreServicePriceHandleServiceImplTest'
.\mvnw.cmd "-DargLine=-javaagent:$agent" "-Dtest=$suites" surefire:test
```

Result: 63 executed, 61 passed, one assertion failure, one error and zero skips. `ServicesOfferedByStoreServiceImplTest.deleteStoreServiceById_CallsRepository` at line 70 expects the former custom delete method, while production uses `deleteById`. Its `save_ReturnsSavedService` at line 97 submits a fixture without the required business service ID.

## ASSESS-402 · Business and store onboarding · 2026-12-09

Ran from clean ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` using the same compiled classes and preloaded Byte Buddy agent.

```powershell
$agent = 'C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar'
$suites = 'BusinessEntityServiceImplTest,BusinessEntityControllerTest,StoreServiceImplTest,StoreControllerTest,FileStorageServiceTest'
.\mvnw.cmd "-DargLine=-javaagent:$agent" "-Dtest=$suites" surefire:test
```

Result: 22 passed, zero failures, errors or skips. Database-backed onboarding authorization and rollback remain unverified.

## ASSESS-402 · User administration · 2026-12-09

Ran from clean ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` using the same compiled classes and preloaded Byte Buddy agent.

```powershell
$agent = 'C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar'
$suites = 'UserControllerTest,UserServiceTest,AuthControllerTest,RBACServiceTest,RBACServicePermissionHierarchyTest'
.\mvnw.cmd "-DargLine=-javaagent:$agent" "-Dtest=$suites" surefire:test
```

Result: 71 passed, zero failures, errors or skips. Database-backed authorization and concurrent or partially failed token mutations remain unverified.

## ASSESS-402 · Standalone contracts · 2026-12-09

Ran from clean ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd` using the same compiled classes and preloaded Byte Buddy agent.

```powershell
$agent = 'C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar'
$suites = 'OrderItemControllerTest,DeliveryInfoControllerTest,ProductLotControllerTest,StoreInventoryControllerTest,ProductLotServiceImplTest,StoreInventoryServiceImplTest'
.\mvnw.cmd "-DargLine=-javaagent:$agent" "-Dtest=$suites" surefire:test
```

Result: 38 executed, 37 passed, one error, zero assertion failures or skips. `ProductLotControllerTest.recordAndListTransactions` errors at line 90 because the fixture does not inject `SecurityContextService`. The earlier order-item service fixture error remains open.

## ASSESS-501 · Dashboard access · 2026-12-09

Ran from clean clapp-dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea`.

- `npm.cmd run build` passed. Vite reported a large minified JS chunk and stale Browserslist data.
- `npm.cmd test` passed two tests in one file, both for order discount mismatch. Configured tests did not cover the access flow.
- `.\node_modules\.bin\tsc.cmd --noEmit -p tsconfig.app.json --pretty false` exited 2 with six syntax diagnostics in `OfferManagementPage.tsx`, beginning at line 382 with an unclosed Container. Browser and live API verification were not run.

## ASSESS-501 · Onboarding and employee workflows · 2026-12-09

Source trace at clean dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea`. No new application tests were run. The earlier build and Vitest results apply to the same revision. The configured tests do not cover these workflows and the legacy business page test is excluded. Browser form, workspace and employee verification remains open.

## ASSESS-501 · Catalog, inventory and promotions · 2026-12-09

Source trace at clean dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea` against ClappN `b4346af5353ba11d07e3b4df60d34fdaec30f5cd`. No new application tests were run. The earlier build and Vitest results apply to the same revision. Workflows in this slice have no coverage in the configured test run.

## ASSESS-501 · POS and orders · 2026-12-09

Ran `npm.cmd test -- src/features/orders/utils/discountMismatch.test.ts` from clean dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea`. Two tests passed. This reran the configured discount mismatch tests from the initial frontend slice. Browser, provider and invoice checks remain pending.

## ASSESS-501 · Customers, bookings and route closeout · 2026-12-09

Source trace at clean dashboard `906ccf724de91f6e762a773d05e9683f55ea70ea`. No new application tests were run. The earlier build and test results apply to the same revision. Customer, booking and administration runtime verification remains open.
