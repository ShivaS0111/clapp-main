# Testing

### Latest portable PostgreSQL start-script checks

2026-12-31. Root `d9c989e` plus untracked `start-postgres.ps1`. Backend `38de8b1` with `db/README.md` updated for the local start command. `powershell -ExecutionPolicy Bypass -File .\start-postgres.ps1` reported that PostgreSQL was already running on port 5432 and that database `clapp` was reachable. After `pg_ctl stop`, the same script started the portable server and confirmed `clapp` on 127.0.0.1:5432. A second run reported the server already running. Flyway stayed at V3. Backend 9090 was not started in this pass.

### Latest Kavya and Express Saloons store and catalog checks

2026-12-30. Root `d9c989e`, backend `38de8b1` and dashboard `7ff0040`. Local `clapp` is PostgreSQL at Flyway V3. Backend `/actuator/health` returned UP. Dashboard 5173 served Vite. Owner APIs created store 1 **Kavya** for business 1 with products, services, packages, POS, bookings, lots, pickup and delivery. Store 1 received the 77 live Ladies Corner products and 6 boutique services, 77 priced offerings, 78 restored lots and Hair Care Combo at ₹220 / MRP ₹350. Owner APIs created store 2 **Express Saloon @ Hitech City** and store 3 **Express Saloon @ Banjara Hills** for business 2 with services and bookings. Both Express stores received the 54 live salon services. Haircut is ₹200 on both branches. Acne treatment facial is ₹300 on Banjara Hills only. PostgreSQL then held 3 stores, 77 products, 60 services, 77 product offerings, 114 service offerings, 78 lots, 1 package, 2 completed cash orders, 3 bookings and 3 customers.

Kavya owner `POST /api/orders/new` sold Hair Rubber Bands for ₹25 cash, recorded the receipt and completed order `#1`. The same owner created Alterations booking `#1` for 2026-12-31 10:00 as `BOOKING_PLACED`. Express owner created Haircut bookings `#2` and `#3`. System Admin opened `/stores` and saw 3 active stores. Kavya `/pos` listed products, services and Hair Care Combo. A guest cash sale of Hair Rubber Bands placed order `#2`, recorded ₹25 cash, and Complete marked it Completed. `/orders` listed both Kavya sales as Payment completed · CASH and Completed. `/bookings` listed Alterations booking `#1`. `/store-offered-products` showed 77 of 77 Kavya products. `/packages` showed Hair Care Combo with 2 Tic-Tac Hair Clips and 1 Alterations. `/manage-lots` showed 77 products and 78 lots; Hair Rubber Bands remaining stock was 22 after the two sales. Express `/store-offered-services` listed 114 offerings. Hitech City Haircut search returned 1 of 54. Unpriced Express services asked for a selling price. Express `/pos` said the feature is disabled. Kavya owner signed in, opened `/pos` with the live catalog, and saw Alterations booking `#1`. Express owner signed in and saw Haircut booking `#2` on Hitech City and booking `#3` on Banjara Hills. Express services without a stored selling price were not given invented prices. Ladies Corner & Boutique type 129 stayed inactive and did not block store create.

### Latest Kavya and Express Saloons signup checks

2026-12-30. Root `d9c989e`, backend `38de8b1` and dashboard `7ff0040`. Local `clapp` is PostgreSQL at Flyway V3. Backend `/actuator/health` returned UP. `POST /api/public/business-signup` created **Kavya Ladies Corner** as business 1 for `kavya@clapp.com` and **Express Saloons** as business 2 for `shishira@clapp.com`. Both owners signed in as `BUSINESS_OWNER` with one accessible business and no stores. PostgreSQL stored two businesses, three users and two active owner memberships. Stores and products stayed 0. Local mail logged `Your Clapp account is ready` for both owner emails. System Admin opened `/businesses` and saw Total Businesses 2, both Active, Kavya Ladies Corner with `kavya@clapp.com` and Express Saloons with `shishira@clapp.com`. The workspace selector listed both businesses. `/business/1` showed Kavya Ladies Corner, Stores (0) and Team Members (1). `/business/2` showed Express Saloons, 0 stores and 1 employee. Business type stayed Not specified because public signup stores the type name only as the description when no description is sent; Kavya kept its supplied description. A store, catalog, lots and a POS sale were not created in this pass.

### Latest PostgreSQL development cutover checks

2026-12-30. Backend `9660cc3` and dashboard `54f0688`. Local `clapp` is a fresh PostgreSQL 16 database at Flyway V3. `mvnw.cmd -B test` passed, 984 tests. `FlywayMigrationHistoryTest` passed. Backend 9090 reported `/actuator/health` UP with database PostgreSQL. Dashboard 5173, design 1 5174, design 2 5176 and website 3 5177 served Vite. The previous MySQL database was dumped to a local backup before the cutover. Operational tenant rows were not imported.

The fresh database holds 129 business types, 266 categories, 280 brands, 37 roles, 207 permissions, 715 role-permission grants, India, INR, platform GST defaults, and Harbor/detailed public site settings. Businesses, stores, products, customers, orders and invoices are 0. One local System Admin account remains so the dashboard can sign in. `capability_setting` has no type-level rows, matching the MySQL backup. Twenty-five brand rows with empty names were already empty in that backup.

`GET /api/public/business-types` returned 129 types. `GET /api/public/site-settings` returned Harbor, detailed content, and visitor switching on. Unauthenticated category, brand and role reads returned 401. System Admin opened `/business-types` with 129 types, including Ladies Corner & Boutique and inactive Audit Firm. `/categories` showed 36 main categories, 230 subcategories and Ladies' Accessories. The product catalog listed 0 products and 280 brands. `/privileges` listed the seeded roles. `/user-role-permissions` showed System Admin with 207 of 207 permissions. `/businesses`, `/stores`, `/orders` and `/invoices` were empty. `/user-management` listed the one System Admin. `/gst-settings` showed TCS on at 1%. `/public-site` showed Harbor, detailed content and visitor switching on. `/capabilities` loaded type defaults, with Customer credit inheriting Enabled. Website 3 `/create-account` loaded public business types. A throwaway business type was created, raising the type count to 130, then removed so the count returned to 129. A new business signup and a POS sale were not run in this empty-tenant pass. Thorough PostgreSQL CI was not run locally. The login form was not retyped; the existing System Admin session continued after the cutover.

Later the same day the local stack was down. Portable PostgreSQL, backend 9090, dashboard 5173 and websites 5174, 5176 and 5177 were started again. Health returned UP on PostgreSQL. Seed counts stayed 129 types, 266 categories, 280 brands, 37 roles, 207 permissions and 715 grants, with businesses, stores, orders and invoices still 0. The System Admin session opened `/home` with 0 orders, 0 employees and 0 stores. `/categories` still showed 266 of 266. `/user-role-permissions` previewed System Admin with every listed area fully allowed. `/pos` asked to select an active store. Website 3 create-account again loaded public business types. A POS sale still needs a store catalog.

### Latest POS customer credit checks

2026-12-30. Backend `78a4e4f` and dashboard `54f0688`. Local `clapp` moved to V77. `CustomerCreditServiceTest`, `OrderServiceImplTest` and `FlywayMigrationHistoryTest` passed, 51 tests. Dashboard `npx tsc --noEmit` passed, scoped ESLint on the credit files passed, and 279 dashboard tests passed, including `cashReceipt.test.ts`, `AdvancedPOSPaymentModal.test.tsx`, `storeSetup.test.ts` and `SaleRecovery.test.tsx`. Backend 9090 reported `/actuator/health` UP. Dashboard 5173 served Vite. Unauthenticated `GET /api/customers/{id}/credit` returned 401.

System Admin opened POS on Kavya. Cash stayed the default tender, and Credit appeared when Customer credit was enabled. Credit without a saved customer stayed blocked with “Select a saved customer to sell on credit.” Throwaway customer Credit Check 20261230 was selected. Order `#68` placed Hair Rubber Bands for ₹25.00 on CREDIT, recorded credit, completed, and generated invoice `#21`. Customer detail showed outstanding ₹25.00, then ₹15.00 after a ₹10.00 repayment, then ₹0.00 after a ₹15.00 repayment. Order `#69` repeated the credit sale, recorded credit, loaded the receipt, and completed. Outstanding returned to ₹25.00, then ₹0.00 after a ₹25.00 repayment. `/orders` listed both sales as Payment completed · CREDIT and Completed. `/capabilities` showed Customer credit Inheriting Enabled. At 390px checkout kept Cash selected, offered Credit, and blocked guest credit. The POS cart was left empty. Customer statements were not printed.

### Latest website 3 checks

2026-12-30. Backend `1d55253`, dashboard `78a9974` and website 3 `9cc7906`. Local `clapp` is at V76. `PublicSiteSettingServiceTest` passed, 3 tests. Dashboard typecheck and the navigation grouping test passed. Website 3 `npm run typecheck` and `npm run build` passed. Backend 9090 reported `/actuator/health` UP. Dashboard 5173 and website 3 5177 served Vite. `GET /api/public/site-settings` from origin 5177 returned Harbor, detailed content, and visitor switching on. Unauthenticated `GET /api/admin/site-settings` returned 401. A business owner `PUT` returned 403.

Website 3 opened with detailed content, switched to Linen, then to regular content. Pricing, `/guides/create-business`, social and create-account loaded. Create account still loaded business types. System Admin opened `/public-site`, published Grove with regular content, and website 3 followed that choice after visitor overrides were cleared. Admin then locked visitor switching, and website 3 showed Theme: Grove and Regular content without switcher buttons. Defaults were restored to Harbor, detailed content, and visitor switching on. At 390px `/benefits` showed the Menu button, Harbor, detailed content and the longer benefit notes. A new signup was not created in this pass. Official social URLs were not added.

### Latest public site design checks

2026-12-30. Design 1 `fb065a2` and design 2 `e9ab167`. Local `clapp` stayed at V75. Design 1 and design 2 `npm run typecheck` passed. Design 2 `npm run build` also passed. Backend 9090 stayed UP. Dashboard 5173, design 1 5174 and design 2 5176 served Vite. `GET /api/public/business-types` from origin 5176 returned 129 types, and the signup preflight allowed that origin.

Design 1 still showed the dark glassy home, Cash POS sample preview, Launch as Open now, and create-account business types. Design 2 showed the light paper and terracotta home, a sample day labeled as not live data, benefits, pricing, `/guides/create-business`, promotions and social placeholders. The design 2 FAQ opened the answer for what happens after account creation. At 390px design 2 used a Menu button. Design 2 create account loaded the business types, created Site Design2 Studio for `site-design2-20261230@clapp.local`, reset the form, and logged `Your Clapp account is ready`. A second signup with the same email returned that the account already exists. The new owner signed in with business id 203 and no stores. Official social URLs were not added. Inbox delivery was not attempted.

### Latest public site benefit redesign checks

2026-12-30. Public site `cfbc6c8`. Public site `npm run typecheck` passed after the redesign, and an earlier `npm run build` also passed. Public site 5174 served Vite. Home now leads with sell, book and run the store from one account. The sample preview switched from Bookings to Cash POS and stayed labeled as not live data. Benefits, `/features`, `/benefits`, pricing, guides, `/guides/create-business`, promotions, social and create-account all stated what the business gets. Pricing still showed Launch as Open now and Studio and Multi-store as Talk to us. The FAQ opened the answer for what happens after account creation. At 390px the header kept Sign in and Create account on one line. Create account still loaded business types. A new signup was not created in this pass. Official social URLs were not added.

### Latest public site checks

2026-12-30. Backend `112bd79` and public site `e9cc289`. Local `clapp` stayed at V75. `PublicBusinessSignupServiceTest`, `BusinessEntityServiceImplTest` and `EmployeeServiceTest` passed, 45 tests. Public site `npm run typecheck` and `npm run build` passed. Backend 9090 reported `/actuator/health` UP. Dashboard 5173 and public site 5174 both served Vite. Local mail stayed in log mode.

`GET /api/public/business-types` returned the live type list. The public site loaded `/`, `/features`, `/pricing`, `/guides`, `/guides/create-business`, `/promotions`, `/social` and `/create-account`. Pricing showed Launch as Open now and Studio and Multi-store as Talk to us. Share links used the page URL. `/social` said the official Facebook, Instagram and YouTube page links are not added yet. At 390px the header kept Sign in and Create account on one line. Create account loaded the business types, created Site Reset Studio for `site-reset-20261230@clapp.local`, reset the form, and logged `Your Clapp account is ready`. A second signup with the same email showed that the account already exists. The new owner signed in as `BUSINESS_OWNER` with business id 202 and no stores. Earlier Site Check Studio remained. Official social URLs were not added. Inbox delivery was not attempted.

### Latest account email checks

2026-12-30. Backend `801a75d` and dashboard `781be70`. Local `clapp` moved to V75. `MustChangePasswordFilterTest`, `PasswordResetServiceTest`, `AuthControllerTest`, `UserControllerTest`, `UserServiceTest`, `EmployeeControllerTest`, `EmployeeServiceTest` and `BusinessEntityServiceImplTest` passed, 110 tests. Dashboard `npm run typecheck` passed, scoped ESLint on the account and recovery files passed, and 279 dashboard tests passed, including `AuthProvider.test.tsx`, `StorePeopleTabs.test.tsx` and `EmployeeManagementPage.test.tsx`. Backend 9090 reported schema `clapp` at version 75, and `/actuator/health` returned UP. Local mail stayed in log mode.

Public forgot-password for a missing email returned the generic success message and wrote no mail. `/reset-password` without a token asked for a reset link. Login shows Forgot password. Register of a throwaway account logged `Your Clapp account is ready`, and the new login did not require a password change. System Admin reset, disable and enable on that throwaway account logged `Password reset`, `Your Clapp account was deactivated` and `Your Clapp account was activated`. Completing the reset page succeeded, and the new password signed in. A new Express Saloons cashier logged `Your Clapp invite`. First login showed Set a new password, and other APIs returned 403 until the password changed. After the change, the cashier reached `/home`. Employee management and store Personnel on `/store/51` both sent a password reset. Employee deactivate and activate logged `Your Clapp staff access was deactivated` and `Your Clapp staff access was activated`. The throwaway cashier was left inactive. Kavya staff were not changed. A new business-owner account email was not created in this live pass. Dark theme was left on `/store/51`.

### Latest header width checks

2026-12-30. Dashboard `5e48af8`. Customer shop body and signed-in dashboard body stay within the header width. Customer Ramu opened `/customer/products`, `/customer/services` and `/customer/home` in dark and light theme. At 1887px, 2200px, 1440px and 390px the filters, tiles, cards and sort control stayed inside the header. Grid and list both stayed inside. The cart stayed empty. System Admin opened `/businesses` and `/orders`. At 2200px the Business Directory and Orders bodies started and ended with the header. At 1920px and 390px they stayed inside. Light theme `/businesses` at 1887px stayed inside. Express Saloons location cards stayed inside the Express header. Dashboard tests were not rerun after this CSS change. Dark theme was left on `/businesses`.

### Latest dark theme tile checks

2026-12-29. Dashboard `04687e6`. Dark theme tiles use `#1b24219e`. System Admin opened `/businesses`, `/user-role-permissions` and `/privileges`. Business tiles, permission groups and role panels used `rgba(27, 36, 33, 0.62)`. Search fields stayed solid `rgb(27, 36, 33)`. Edit Business opened with a solid dialog and Cancel closed it without a save. Express Saloons location cards used the same translucent fill, and light theme cards stayed `rgb(255, 252, 247)`. Customer Ramu opened `/customer/home`, `/customer/products` and `/customer/services`. Home tiles and catalog cards used `rgba(27, 36, 33, 0.62)`, and product and service names and prices stayed readable. The cart stayed empty. Dark theme was restored and left on `/businesses`.

### Latest permission page checks

2026-12-29. Dashboard `d674b9e`. `npm run typecheck` passed, scoped ESLint on the permission page files passed, and 279 dashboard tests passed, including `permissionDisplay.test.ts`, `PrivilegesPage.test.tsx` and `UserRolePermissionsPage.test.tsx`. System Admin opened `/user-role-permissions`. The empty state asked for a person or a role. Kavya showed `87 of 207 permissions allowed · Business Owner`. Search for `view store` listed Allowed rows for View store, View store metrics, View store product and View store service. Allowed and not allowed search for `delete store` showed Delete store as Not allowed. Cashier preview showed `14 of 207 permissions allowed`. Ramu showed that the account has no staff role. The page had no save control. `/privileges` showed Access Privileges, readable role names and checkbox rows. Business Owner showed 87 of 207, and Cashier showed 14 of 207. Search, Allowed only, the Store area filter and light theme stayed readable. At 800px both pages stacked the chooser above the permission list. No permission checkbox, Allow all or Remove all was used. Business Owner stayed at 87 and Cashier stayed at 14. Dark theme was left on `/user-role-permissions`.

### Latest translucent dark gray background checks

2026-12-29. Dashboard `5099c65`. Dark theme backgrounds that previously used `#31403b` now use `#31403b52`. Kavya owner opened `/store/1`. **Back to Stores** and **Edit Store** computed to `rgba(49, 64, 59, 0.32)`. Dashboard tiles stayed `rgba(27, 36, 33, 0.62)`. `/store-offered-products` sales activity cards and the table header used the same translucent fill, and product names and prices stayed readable. The product search field stayed solid `rgb(27, 36, 33)`. Light theme table headers stayed `rgb(249, 250, 251)`, and light tiles stayed `rgb(255, 252, 247)`. Dark theme was restored and left on `/store-offered-products`.

### Latest store page order list checks

2026-12-29. Dashboard `7586d53`. `npm run typecheck` passed, scoped ESLint on `StorePage.tsx`, `SalesReport.tsx` and `SalesReport.test.tsx` passed, and 273 dashboard tests passed, including `SalesReport.test.tsx` and `StoreOrders.test.tsx`. Kavya owner opened `/store/1`. Overview Recent Activity listed Order `#67` ₹50.00 Completed, then `#66`, `#65` and `#64` Cancelled, all on 12/29/2026. The Orders tab listed `#67`, `#66`, `#65`, `#64`, `#63`, `#62`, `#61` and `#60` first. The Sales tab listed 16 settled sales starting with Order `#67` · 2026-12-29 ₹50.00 and ending with Order `#1` · 2026-12-24 ₹1,329.20. No order was cancelled and no store edit was saved. Dark theme was left on `/store/1`. The browser session then ended on the sign-in page.

### Latest translucent tile checks

2026-12-29. Dashboard `b866140`. Dark theme `/businesses` and `/store-offered-services` tiles and cards used `rgba(27, 36, 33, 0.62)`. Business names, counts, service prices and booking totals stayed readable. The service search field stayed solid `rgb(27, 36, 33)`. Edit Business opened with a solid dialog and Cancel closed it without a save. Light theme `/businesses` tiles stayed `rgb(255, 252, 247)`. Dark theme was left on `/businesses`.

### Latest header and Craftline bar checks

2026-12-29. Dashboard `7d70915`. `npm run typecheck` passed, scoped ESLint on the shell and workspace switcher files passed, and 272 dashboard tests passed. Kavya owner opened `/store-offered-services` and `/businesses`. In light theme both bars were 64px on `rgb(20, 48, 45)`. In dark theme both bars were 64px on `rgb(13, 28, 26)`. The bottoms met, and a vertical line separated the sidebar from the header. The title, workspace labels, theme control and notifications stayed readable. Notifications opened on the light header. Store navigation still worked. At 780px the open drawer Craftline bar and the header were both 64px. At 390px the header wrapped and kept the title and controls visible. Dark theme was left on `/businesses`.

### Latest dark theme divider checks

2026-12-29. Dashboard `584d8d9`. 272 dashboard tests passed. In dark theme, `/businesses` table rules, the business tile divider above View Details, `/stores` group and table rules, `/customers` row dividers and `/orders` row dividers used `rgba(232, 238, 233, 0.14)`. The earlier light gray `rgb(229, 231, 235)` lines were gone on those pages. Search fields kept a visible border. Light theme on `/businesses` still used the light gray dividers, and the filter controls stayed readable. Dark theme was left on `/businesses`.

### Latest business list description checks

2026-12-29. Dashboard `78cbcee`. `npm run typecheck` passed, scoped ESLint on `BusinessRow.tsx` and `BusinessTable.tsx` passed, and 272 dashboard tests passed. Kavya owner opened `/businesses`. The list tile and the wide table no longer show the description. Contact `+91 8985929504`, hours `Mon, Tue, Wed, Thu, Fri 09:00 - 18:00` and address `Plot No.9, Veeramani Colony, Jillelguda, Hyderabad, India` stayed on the tile. The info icon beside **Kavya Retail Business** showed **Beauty, Fashion & Essentials – All in One Place**, and a second click hid it. The icon click stayed on `/businesses`. **View Details** showed Established and Revenue. Edit opened the existing business and Cancel closed it without a save. Search for `Beauty` still found Kavya. The same tile was checked at 780px and 390px, and in light and dark theme. Description was left hidden, details were closed, and dark theme was restored.

### Latest catalog search checks

2026-12-29. Backend `f67685f` and dashboard `91e79bd`. Local `clapp` moved to V74. `CatalogSearchNamesTest`, `BusinessProductServiceImplTest`, `BusinessServicesServiceImplTest`, `CustomerAppServiceTest` and `FlywayMigrationHistoryTest` passed, 38 tests. Dashboard `npm run typecheck` passed, scoped ESLint on the search files passed, and 272 dashboard tests passed, including `catalogSearch.test.ts` and the customer search case in `CustomerShop.test.tsx`. Backend 9090 reported schema `clapp` at version 74, and `/actuator/health` returned 200. An 81-character search name returned 400. Hair Rubber Bands was given the temporary search name `हेयर बैंड` for the live check, then restored to no search names with both categories kept. Customer search for `हेयर` returned 1 product, and `bands hair` returned the matching hair-band products. Service search for `stitching dress` left Dress Stitching, and clicking that suggestion filled the search box. Kavya owner opened Store Offered Products and Product Management; `हेयर` left only Hair Rubber Bands, and the product edit form showed that search name. POS search for `हेयर` listed Hair Rubber Bands, and `bands hair` listed the matching products. Package search for `combo hair` and `alterations` kept Hair Care Combo. The package item picker found Designer Hair Clips for `clips designer`. Subscription search for `stitching dress` left Flexible Package, and the edit form showed Search names. Service Management search for `stitching dress` left Dress Stitching, and the service edit form showed Search names. Express Saloons showed no published offerings, so that public search was not exercised. The POS cart stayed empty. Hair Rubber Bands search names were left empty.

### Latest prescription upload checks

2026-12-29. Backend `207c333` and dashboard `1c3b52e`. Local `clapp` moved to V73. `OrderPrescriptionTest`, `FileStorageServiceTest`, `StoreSetupTest`, `OrderServiceImplTest`, `OrderControllerTest`, `CapabilityEngineTest`, `CustomerAppServiceTest`, `CustomerServiceDiscoveryTest` and `CustomerShoppingIT` passed, and backend test compile passed. Dashboard `npm run typecheck` passed, scoped ESLint on the prescription files passed, and 268 dashboard tests passed, including the prescription cases in `CustomerShop.test.tsx` and `OrderBreakdown.test.tsx`. Backend 9090 was restarted on the current source. With Kavya prescription upload off, `POST /api/orders/new` with a prescription ID returned 400. After enabling the store switch, a PDF upload succeeded, order `#64` saved prescription ID `RX-19` and the file, and an order with neither field still placed. Customer pickup order `#66` saved `RX-CUST` and a customer-uploaded PDF. Those three orders were cancelled. System Admin opened `/capabilities` for Kavya and saw **Prescription upload** inheriting Disabled, then Enabled while the override was on. Add Store showed **Prescription upload** on Configure later after Products was selected. POS checkout for Hair Rubber Bands showed optional Prescription ID and Prescription file. `/orders/64` and the expanded Orders row showed **Prescription for dispensing** and `RX-19`. Customer `ramu@clapp.local` opened **Order for pickup** and the cart, and both showed the optional prescription fields. The cart was left empty. Kavya prescription upload was returned to Inherit, so the switch is off again.

### Latest store location and offering checks

2026-12-29. Backend `9475dce` and dashboard `6d6ed3d`. Local `clapp` moved to V72. `StoreSetupTest`, `StoreServiceImplTest`, `StoreControllerTest` and `StoreCurrencyTest` passed. Dashboard `npm run typecheck` passed, scoped ESLint on the store form files passed, and 266 dashboard tests passed, including `storeSetup.test.ts` and `StoreEditRoute.test.tsx`. An incomplete `POST /api/stores` returned 400 **Area is required**. A product-only create saved Karmanghat, Hyderabad, Telangana and India, set point of sale and pickup, turned bookings and packages off, and left delivery and lots unset. That API store was deleted. System Admin opened `/stores` in the dark theme. Add Store showed location, area, city, state, optional latitude and longitude, and products, services and packages. Choosing products required point of sale and left pickup, delivery and lots on Configure later. Choosing services required bookings and left home visits and the other service options unset. Choosing packages required package sales. **Setup Check Store** was created under Kavya with pickup enabled, reopened with the same location and offerings, and deleted. The list returned to 4 stores. Editing existing Kavya still opened, and Update stayed disabled until the new location fields and country are filled.

### Latest dark theme checks

2026-12-29. Dashboard `8ae3c10`. `npm run typecheck` passed, scoped ESLint on `LoginPage.tsx`, `useTheme.ts` and `ExpressSaloonsPage.tsx` passed, and 264 dashboard tests passed. Dark theme was checked on login, Express Saloons, the customer shop, and signed-in System Admin, Kavya owner, Kavya store admin and Express Saloons owner screens. POS notifications showed order number, store, status, payment state and time. Employee initials **K**, **P** and **VCA** stayed readable. Lot chips **Kavya Retail Business**, **Kavya** and **All products** stayed readable. Product Management filters, catalog prices, product detail prices, order `#63` details, invoice and payment tabs, customer Ramu totals, and analytics totals stayed readable. Customer home, products, services, sellers, seller catalog, Hair Rubber Bands detail, purchases, bookings, wishlist, cart, subscriptions, updates and the profile menu stayed readable. Light theme still showed the product filters, lot chips and employee initials. Login now labels the account field **Email** and says to sign in with the account email. The salon owner session was left on `/bookings` with dark theme on. The customer cart was left empty.

### Latest customer catalog list layout checks

2026-12-29. Dashboard `4add668`. Customer `ramu@clapp.local` opened `/customer/products` at 1189px and switched to List. The list showed two cards per row, with **Hair Rubber Bands** and **Tic-Tac Hair Clips** sharing the first row, and **Add to cart** and **Order for pickup** staying readable. **Order for pickup** expanded that card across the list width, and Cancel closed the form without placing an order. `/customer/services` used the same two-column list, with **Designer Blouse Stitching** and **Dress Stitching** sharing a row. **Book service** expanded that card across the list, and Cancel closed the booking form. At 1120px both catalogs still used two list columns. At 1119px and 800px the list stayed one column. `CustomerShop.test.tsx` passed 31 tests. The cart was left empty, filters were cleared, and the catalog was left in grid at the top of the page.

### Latest customer catalog scroll checks

2026-12-29. Dashboard `80ece61`. The customer shop header stays outside the scrolling catalog, so the filter sidebar now sticks to the top of that scroll area. Customer `ramu@clapp.local` opened `/customer/products` and scrolled. The filters stayed 24px below the header, and the empty band above **FILTERS** was gone. The same alignment held in list view and on `/customer/services`. Clicking **Hair Accessories** after scrolling still returned 17 results. `CustomerShop.test.tsx` passed 31 tests. The cart was left empty, filters were cleared, and the catalog was left in grid at the top of the page.

### Latest customer discount and product label checks

2026-12-29. Backend `0d6f2e4` and dashboard `cc5e204`. `CustomerAppServiceTest` and `CustomerServiceDiscoveryTest` passed. `npm run typecheck` passed, scoped ESLint on `HighlightChip.tsx`, `CustomerShop.tsx`, `CustomerShop.test.tsx` and `customerAppService.ts` passed, and 264 dashboard tests passed, including the brand-label, hidden master-name and discount cases in `CustomerShop.test.tsx`. Backend 9090 was restarted on the current source. Customer `ramu@clapp.local` opened `/customer/products`. The live shop returned MRP on all 77 products and all 5 services, and each MRP was above the selling price. **Hair Rubber Bands** showed **37.5% off**, **₹25.00**, **MRP ₹40.00** and **Seller 5.0 ★**, with no category label on the tile. Searching Face Wash left the **Himalaya** brand, **33.6% off** and **MRP ₹149.00**. The Face Wash detail page showed the store name, brand, discount, rating, price and MRP, and did not show a master-product or category label. Clicking **Himalaya** filtered the catalog to that product. The sidebar **Hair Accessories** filter still returned 17 results, and list view kept the discount labels. `/customer/services` showed the same discount, MRP and seller rating, with categories only in the sidebar. Dark mode kept the discount labels readable. The cart was left empty, filters were cleared, and the catalog was left in grid with the light theme.

### Latest category and brand highlight checks

2026-12-29. Dashboard `9a8a7a7`. `npm run typecheck` passed, scoped ESLint on `HighlightChip.tsx`, `CustomerShop.tsx` and `CustomerShop.test.tsx` passed, and 263 dashboard tests passed, including the new category and brand label case in `CustomerShop.test.tsx`. Customer `ramu@clapp.local` opened `/customer/products`. Category and brand labels were 11px colored text with no rounded border or fill. Clicking **Hair Accessories** filtered the catalog to 17 results and checked that category. Searching Face Wash and clicking **Himalaya** left 1 Himalaya result after the search was cleared. List view kept the same small labels. On the Hair Rubber Bands detail page, clicking **Hair Accessories** returned to the filtered catalog. `/customer/services` showed the same small category labels. Dark mode kept those labels readable. Signed-in staff catalog pages were not rechecked in this pass.

### Latest customer catalog layout checks

2026-12-29. Dashboard `6418556`. `npm run typecheck` passed, scoped ESLint on `CustomerShop.tsx`, `CustomerShop.test.tsx` and `CustomerAppPage.tsx` passed, and 262 dashboard tests passed, including the new list and grid case in `CustomerShop.test.tsx`. Customer `ramu@clapp.local` opened `/customer/products` at 1236px. The catalog started in grid with 4 columns, and each tile showed a surface fill and box shadow. Switching to List showed horizontal rows with the same shadow, **Add to cart** or **View cart**, and **Order for pickup**. Adding Hair Rubber Bands from list view showed **1 Cart**, and **Order for pickup** opened the pickup form in both layouts. Cancel returned to the tile actions. `/customer/services`, `/customer/wishlist` and the Kavya seller catalog used the same Grid and List control. A 390px reload started in list, Grid switched to 2 columns, and List returned. An 800px reload also started in list. Dark mode kept the catalog paper, heading and tiles readable. Removing the cart line left **0 Cart**.

### Latest customer tile and cart checks

2026-12-29. Dashboard `c25ef52`. `npm run typecheck` passed, scoped ESLint on `CustomerShop.tsx` passed, and 261 dashboard tests passed, including `CustomerShop.test.tsx`. Customer `ramu@clapp.local` opened `/customer/products` at 1920px. The catalog used 6 columns and tiles measured 246 by 393, down from 292 by 525. **Add to cart** and **Order for pickup** fitted on the tile. A 390px viewport used 2 columns and stacked those labels without overflow. `/customer/services` kept **Add to cart** and **Book service**. Adding Hair Rubber Bands showed **1 Cart** and changed the tile action to **View cart**. Adding Tic-Tac Hair Clips made **2 Cart**. View cart opened `/customer/cart` with both lines and a ₹60.00 pickup subtotal. Increasing Hair Rubber Bands made quantity 2, **3 Cart** and ₹85.00. Reload kept those lines. Decreasing and removing items returned the cart to empty. **Order for pickup** opened the pickup form, and Cancel returned to the tile actions. No order was placed.

### Latest selected status tab checks

2026-12-29. Dashboard `6a9fce9`. `npm run typecheck` passed, scoped ESLint on `DeliveriesPage.tsx` and `OrderManagementPage.tsx` passed, and 261 dashboard tests passed. System Admin opened `/deliveries`. The selected **Active 0** tab used the brand fill with white text. **Delivered 1** stayed readable after the click and listed Order #62. Dark mode kept **Delivered 1** readable. `/orders` showed **All 27** and **Completed 12** with the same readable selected label.

### Latest customer route checks

2026-12-29. Dashboard `db32a59`. `npm run typecheck` passed, scoped ESLint on the changed customer-route files passed, and 261 dashboard tests passed, including `customerRoutes.test.ts` and `CustomerShop.test.tsx`. Unauthenticated `/customer/products` showed Sign in to your account. Customer `ramu@clapp.local` signing in from `/` landed on `/customer/home` with Ramu, 77 products, 5 services, 16 purchases and 7 bookings. Signing in from `/customer/products` kept that products URL and showed Products 77 results. Direct visits loaded `/customer/services` (5 results), `/customer/sellers` (Kavya and Express Saloons), `/customer/purchases`, `/customer/bookings`, `/customer/cart`, `/customer/wishlist`, `/customer/subscriptions` (Kavya Care Monthly) and `/customer/updates`. `/customer` and `/customer/not-a-section` redirected to `/customer/home`. Shop, account and home tiles changed the URL. Reload kept `/customer/products`. `/customer/products#product-1-1` opened Hair Rubber Bands. Staff `/customers` still opened Customer Management. A staff visit to `/customer/products` returned to `/home`.

### Latest unique style checks

2026-12-29. Dashboard `3eb6262`. `npm run typecheck` passed, scoped ESLint on the changed dashboard files passed, and 259 dashboard tests passed, including `BusinessListPage.test.tsx`, `FallbackDashboard.test.tsx` and `DashboardShell.test.tsx`. System Admin signed in as `admin@clapp.local` with Kavya / Store Kavya. The floating theme control is gone. The shell header Dark/Light button switched the product page to dark paper and back. `/businesses` showed Spa & Salon for Express Saloons and Ladies Corner & Boutique for Kavya Retail Business. `/business/101` used the cream business tile and showed Ladies Corner & Boutique. `/store/1` used the cream store tile and brand tabs. Shell titles on those detail routes were Store, Business and Product. `/customers/1` used the cream customer header. Store Offered Products and Services used the shared header with Table, Grid, catalog and Add actions. `/orders/57` showed Order #57 with Kavya · Ramu. Home, profile, GST, capabilities, categories, privileges, user role permissions, deliveries, subscriptions, audit, scheduling, serials, quotes, job cards, analytics, invoices, stores, customers, orders, bookings, promotions, packages, lots, catalogs, home visits, users and employees loaded without a runtime overlay. POS product tiles stayed cream with readable names and prices. `user_data` keys no longer included `password`. Dark product prices stayed readable after the gray text remap. Signed-in owner, store admin, customer and salon pages still need the same width and style check.

### Previous unique style checks

2026-12-29. Dashboard `a631937`. `npm run typecheck` passed, scoped ESLint on the changed POS files passed with only the existing CSS ignore warning, and 259 dashboard tests passed, including `CartSummary.test.tsx` and `AdvancedPOSPaymentModal.test.tsx`. System Admin opened `/pos` for Kavya. The page used the shared Point of Sale header and the same content column as home: left edge 272 and width 1632. Featured product tiles were cream with dark names and teal prices. Adding Hair Rubber Bands put one line in the cart, quantity 2 made the estimated payable ₹50.00, search for Bobby found Bobby Pins, Save as Draft opened Drafts, Resume restored the cart, Back to cart kept cash checkout available, and Orders listed 24 store orders. Business Types icon boxes stayed brand teal. Remaining uniqueness work still includes mixed page headers, the floating theme control, and store or business gradient banners.

### Previous unique style checks

2026-12-29. Dashboard `e2a07f1`. `npm run typecheck` passed, scoped ESLint on the changed dashboard files passed with only the existing CSS ignore warning, and 259 dashboard tests passed, including `DashboardShell.test.tsx`. System Admin signed in and opened home, profile, GST, capabilities, orders, order `#57`, lots, categories, users, products, POS, store `Kavya` and product `Hair Rubber Bands`. Those pages shared one content column: left edge 272 and width 1632, or 1622 when the page scrollbar was visible. Profile showed the account email. A signed-in visit to `/login` returned to `/home`. Dark login kept the dark paper and card surfaces. Remaining uniqueness work still includes mixed page headers, the floating theme control, and store or business gradient banners.

### Previous unique style checks

2026-12-29. Dashboard `8cc631f`. `npm run typecheck` passed, scoped ESLint on the changed dashboard files passed, and 259 dashboard tests passed, including `Card.test.tsx`, `ListPager.test.tsx` and `ExpressSaloonsPage.test.tsx`. Login, the dashboard shell, customer shop and Express Saloons now share IBM Plex Sans, a compact type scale, one tile border and radius, and the teal brand color. Login showed **Sign in to your account** at 15px with cream tiles and a teal Sign in button on desktop and a 390px viewport. Express Saloons used the same font, 8px tiles and compact headings. `/orders` redirected to sign-in, so signed-in dashboard tiles and tables were not checked live.

### Latest name, highlight, filter and link checks

2026-12-29. Backend `fad6156`, dashboard `b9e7b63`. `npm run typecheck` passed, scoped ESLint on the changed dashboard files passed, and 259 dashboard tests passed, including `currencyName.test.ts` and `OrderBreakdown.test.tsx`. Lists now show store, business, customer and currency names, highlight brand, category, master product and `% off`, add customer, invoice, package and promotion filters, autofill offering filters from the workspace, and link names to the next screen with a shared back link. Backend compile passed and 9090 restarted. Unauthenticated `GET /api/store-product` returned 401. Login showed **Sign in to your account**. Express Saloons still reported **The branch catalog is temporarily unavailable.** `/orders`, `/customers` and `/store-offered-products` redirected to sign-in, so signed-in names, highlights, filters and links were not checked live.

### Latest pagination and stable list layout checks

2026-12-29. Dashboard `901ed97`. `npm run typecheck` passed, scoped ESLint on the pagination files passed with only the existing MembershipHistory Fast Refresh warning, and 258 dashboard tests passed, including `ListPager.test.tsx`. Remaining list screens now page through the shared pager. The pager stays visible, sticks to the bottom of the list frame, keeps a reserved list height, and resets to the first page when filters change. Express Saloons showed **Showing 0 to 0 of 0** with a stable pager while the branch catalog was unavailable, and changing rows per page kept that pager in place. `/orders` redirected to sign-in, so signed-in page changes were not checked live.

### Latest layout and scroll checks

2026-12-29. Dashboard `e098b4b`. `npm run typecheck` passed, scoped ESLint on the layout files passed, and 256 dashboard tests passed, including `DashboardShell.test.tsx`. The shell keeps the sidebar and top header fixed and scrolls `#dashboard-content`. The customer shop keeps `.market-header` fixed and scrolls `.market-main`. Login showed **Sign in to your account** at 20px. `/home` redirected to sign-in, so signed-in body scrolling was not checked live.

### Latest catalog menu checks

2026-12-29. Dashboard `8dab129`. `npm run typecheck` passed, scoped ESLint on the changed files passed, and 256 dashboard tests passed, including `DashboardShell.test.tsx`, `singleStore.test.ts` and `singleStorePages.test.tsx`. Business-owner navigation no longer lists `/manage-products` or `/manage-services`. System Admin navigation still includes both. Store offering pages show Product catalog and Service catalog links when the signed-in account can open those routes. `/store-offered-services` redirected to sign-in, so the signed-in sidebar and offering-page links were not checked live.

### Latest store offering sale price checks

2026-12-29. Backend `0752166`, dashboard `8cd5b53`. ProductSellingPriceResolverTest, OrderCatalogPriceResolverTest, OrderAllocationServiceImplTest, ProductsOfferedByStoreAssignValidationTest, ProductsOfferedByStoreServiceIdorTest, ServicesOfferedByStoreServiceImplTest, StoreOfferedProductControllerTest, StoreOfferedServiceControllerTest, StoreItemPriceServiceIdorTest, OrderServiceImplTest, CustomerServiceDiscoveryTest, FlywayMigrationHistoryTest and PackagesOfferedByStoreServiceImplTest passed. Dashboard typecheck passed, lint had only the existing preview and membership-history warnings, and 255 dashboard tests plus the new store-product create price test passed. Local `clapp` migrated to V71. Backend 9090 restarted and reported UP. Unauthenticated `GET /api/store-product` and `GET /api/store-service` returned 401. Signed-in browser checks of offering create, POS and no-lot sales were not completed because `/store-offered-products`, `/store-offered-services` and `/pos` redirected to sign-in.

### Latest delivery fee checks

2026-12-29. Backend `794a4e5`, dashboard `96ed261`. DeliveryRulesTest, OrderServiceImplTest, CustomerAppServiceTest, CustomerServiceDiscoveryTest, FlywayMigrationHistoryTest and InvoiceServiceImplUnitTest passed. Dashboard typecheck passed and 255 dashboard tests passed, including the delivery fee display and the store delivery-rules save. Local `clapp` migrated to V70. Backend 9090 restarted and reported UP. Unauthenticated `GET /api/delivery-rules/1` returned 401. Signed-in browser checks of `/deliveries`, customer checkout and a paid delivery refund were not completed because the previously used local logins were rejected. Full notes are under Delivery fees, areas and paid refunds.

### Latest paid add-on duration checks

2026-12-29. Backend `a116e04`, dashboard `4a15f52`. CapabilityEngineTest and CustomerAppServiceTest passed. Dashboard typecheck passed, focused lint passed, and 254 dashboard tests passed, including the extended 65-minute customer visit and the store duration choice. Local `clapp` stayed at V69. Backend 9090 restarted on the current source. Signed-in browser checks of `/capabilities`, customer booking and staff duration were not completed because the previously used local logins were rejected. Full notes are under Paid add-on duration.

### Latest package window checks

2026-12-29. Backend `d3e3037`, dashboard `2c4e85b`. 79 focused backend tests and 252 dashboard tests passed. Chrome verified package rebooking at the full 60-minute window and hid a disabled employee. Full notes are under Package window regression.

### Latest visit feedback checks

2026-12-29. Backend `6a6896c`, dashboard `1155ee8`. 78 focused backend tests and 252 dashboard tests passed. Signed-in checks saved and edited visit ratings. Full notes are under Completed visit feedback.

### Latest membership history checks

2026-12-29. Backend `96ffea1`, dashboard `bcd1f82`. 77 focused backend tests and 250 dashboard tests passed. Signed-in checks covered used, reserved and remaining visits and previous terms. Full notes are under Customer membership history.

### Latest rebooking checks

2026-12-28. Backend `4160ff5`, dashboard `6064e03`. 74 focused backend tests and 246 dashboard tests passed. Chrome booked a new paid visit and a subscription visit from completed history. Full notes are under Customer rebooking.

### Latest package staffing checks

2026-12-28. Backend `a82628b`, dashboard `c91c446`. 73 focused backend tests and 240 dashboard tests passed. Chrome assigned two professionals to one package visit and rejected overlaps. Full notes are under Package staffing.

### Latest add-on checks

2026-12-28. Backend `55b45e8`, dashboard `2d1b2f2`. 65 focused backend tests and 240 dashboard tests passed. Browser checks covered add-on quotes, disable, invoices and retained booked prices. Full notes are under Service add-ons.

### Professional pricing

2026-12-28. Backend `5852d79`, dashboard `9e763c9`. Isolated checks covered hidden rates, blocked writes and invoices at the professional price and the regular price. Chrome verified INR 375 enabled and INR 200 disabled.

### Store offering filters and insights

2026-12-28. Backend `270417f`, dashboard `54987e0`. `OfferingInsightsServiceTest` passed, covering sales, today's orders, bookings and store scope. A temporary read-only run against the local `clapp` database executed the product and service queries. Dashboard typecheck, scoped ESLint and the test suite of 235 tests passed after updating the single-store filter assertion. A sample-data browser preview checked both offering pages, category and brand filters, the empty state, clearing filters, the period change, the grid view, the catalog product and service stat cards and a 390px layout. Live data was not checked because no signed-in session was available.

### Business analytics

2026-12-28. Backend `a8d1f0b`, dashboard `1e626eb`. `AnalyticsCalculatorTest` and `AnalyticsServiceTest` passed with the customer and store test classes. A temporary read-only run against the local `clapp` database executed every analytics query and rendered the PDF. The local backend restarted. Dashboard typecheck, scoped ESLint and 232 tests passed. A sample-data browser preview checked the dashboard summary, every analytics tab, the period, grouping and store filters, CSV and PDF downloads, the Business and Store tabs, customer insights and product performance, on desktop and at 390px. Live data was not checked because no signed-in session was available.

### Professional selection on catalog booking

2026-12-28. Backend `b610895`, dashboard `90cb74b`. `CustomerAppServiceTest`, `CustomerServiceDiscoveryTest` and `CustomerCatalogTest` passed, covering the chosen employee on booking and rescheduling. The local backend restarted. Dashboard typecheck, scoped ESLint and 223 tests passed. A sample-data browser preview checked the hidden picker when the setting is off, the empty list, choosing a professional and the cart form at 390px. Live data was not checked because no signed-in session was available.

### Service coverage and seller filter

2026-12-28. Backend `3e86a60`, dashboard `4fd812b`. `ServiceCoverageTest`, `CustomerServiceDiscoveryTest`, `CustomerCatalogTest`, `CustomerAppServiceTest`, `BusinessServicesServiceImplTest` and `ServicesOfferedByStoreServiceImplTest` passed. `ServerApplicationTests` applied V65 to the local database and the backend restarted. `CustomerShoppingIT` could not run because `clapp_customer_shop_test` does not exist locally. Dashboard typecheck, scoped ESLint, 221 tests and the production build passed. A sample-data browser preview checked coverage entry in the service form, the location preferences, discovered services, the unlinked seller page, booking from the cart and the seller search and multi-select, on desktop and at 390px. Live data was not checked because no signed-in session was available.

### Upstream merge

2026-12-28. Backend `43df316` and dashboard `bf443fa`. The full backend suite ran 937 tests. 936 passed, and `ServerApplicationTests` passed on rerun after stale build migrations were removed and the local Flyway history was renumbered. Startup validated 64 migrations. Dashboard typecheck, scoped ESLint and 216 tests passed, including a new test for a coupon on a delivery cart from an unlinked seller. A sample-data browser preview showed the delivery cart with the coupon field and hid My activity for an unlinked seller. A live signed-in pass remains open.

### Store orders layout

2026-12-28. Dashboard `6da2b30`. Typecheck, scoped lint and 56 store, customer and order tests passed. Chrome checked `StoreOrders` with sample data on desktop and at 390px, including expansion, date filtering and cancellation. Live data was not checked because no signed-in session was available.

### Customer coupon and promotion assignment

2026-12-28. Backend `c429695`, dashboard `55cd694`. `CustomerRelationshipServiceTest` and `RbacSeedDataConsistencyTest` passed, and the local backend restarted with the new permission. Dashboard typecheck, scoped lint and 84 customer, store, customer app and POS tests passed. Chrome checked the store customer shortcut, store switching, the empty state, assignment and custom coupon creation with mocked API responses on desktop and at 390px. Live data was not checked because no signed-in session was available.

### Customer bookings, subscriptions and payments

2026-12-28. Backend `4e41a7c`, dashboard `1c54676`. `CustomerRelationshipServiceTest` and `RelationshipActivityTest` passed, and the local backend restarted. Dashboard typecheck, project-wide lint and 208 tests passed. Chrome checked `RelationshipOverview` with sample data on desktop and at 390px. Live data was not checked because no signed-in session was available.

### Shared date filter and readable statuses

2026-12-28. Backend `1a0b4a9`, dashboard `2d42967`. `AuditEventServiceTest` and `AuditCaptureFilterTest` passed, and the local backend restarted with the new audit queries. Dashboard typecheck, project-wide lint and 207 tests passed, including `BookingManagementPage.test.tsx`. Chrome checked the filtered screens with mocked API responses, including custom ranges and a 390px booking layout. Live data was not checked because no signed-in session was available.

### Store Personnel and Customers tabs

2026-12-28. Backend `da19a8f`, dashboard `0fe1afb`. 43 employee backend tests passed, including `EmployeeMapperTest`. Dashboard typecheck, project-wide lint and 204 tests passed, including `StorePeopleTabs.test.tsx`. Chrome checked `StorePage` with mocked API responses: employee editing kept unchanged assignments, customer creation used the store, unread messages opened `/customers/1?chat=1`, and both tabs fit 390px. The shared form also saved from `/customers`. Live data was not checked because no signed-in session was available.

### Store staff navigation and single-store scope

2026-12-28. Backend `a7c3197`, dashboard `7c0c8f7`. `RbacSeedDataConsistencyTest` and `RolePermissionMatrixAspectTest` passed 186 tests. Local backend startup synced `CASHIER` to 14 permissions. Dashboard typecheck, project-wide lint and 191 tests passed, followed by 7 new tests in `singleStorePages.test.tsx` covering redirects, offering lists and dialogs, Lots and employee assignment. Live browser checks were not run: the owner session had expired and the Thorough fixture logins returned 401.

### Chat notifications and unread counts

2026-12-28. Backend `cf75af9`, dashboard `ad6f830`. `CustomerRelationshipServiceTest` and seller tests passed. Dashboard typecheck, scoped ESLint and 26 customer, customer-app and shell tests passed. The migration, now V64, was applied locally. Chrome opened `/customers/1?chat=1` on the Chat tab, and the vendor unread and mark-read endpoints responded. A customer-sent message, its bell alert and the customer-side counts were not exercised live because no customer session was available.

### Customer relationship pages

2026-12-28. Backend `31fa98c`, dashboard `4215539`. Focused backend tests for promotions, orders, customers and pickup passed, including `CustomerRelationshipServiceTest`. Dashboard typecheck, scoped ESLint and 60 customer, customer-app and POS tests passed.

Chrome as the Kavya owner opened Ramu's profile with 14 orders, ₹5,643.20 spent and ₹1,696.20 saved. Order details expanded. Coupon `VIP33LTFRQ` was created and its preview applied only to Ramu. A chat message was sent, and the coupon and message persisted after reload. The 390px mobile layout was checked. Promotions listed the coupon.

The customer-side view and coupon checkout were covered by component tests only, because no customer session was available. Multi-business scoping was covered by unit tests only.

### Shared date filter

2026-12-28. Dashboard `3f2f4fb`. `npx vitest run src/features/orders` passed 14 tests. Typecheck and scoped ESLint passed. Chrome opened `/deliveries` on Today with 3 deliveries. Yesterday and a custom range before today showed none. `/orders` still opened on All time and Today showed 3 of 24 orders.

### Lot stock value

2026-12-28. Dashboard `280a442`. `npx vitest run src/features/lots src/features/storeOfferedProduct` passed 14 tests. Typecheck and scoped ESLint passed. Chrome showed Hair Clutches with 22 remaining at ₹682.00 cost and ₹990.00 selling value, and 2 blocked at ₹62.00 and ₹90.00. The Designer Hair Clips group matched the sum of its two lots, and the product detail page showed the same lot values.

### Staff home delivery

2026-12-28. Backend `5ced912` and dashboard `92381f0`. `.\mvnw.cmd "-Dtest=DeliveryWorkflowTest,OrderServiceImplTest,OrderControllerTest" test` with the Byte Buddy agent passed 54 tests. `npx vitest run src/features/orders src/features/pos src/components/shell src/routes` passed 71 tests, and the checkout tests passed again after the last edit. `npm run typecheck` and scoped ESLint passed.

Chrome on Kavya placed delivery order 58 from POS, edited its address, packed it, assigned Ravi, sent it out, recorded ₹20 cash and marked it delivered. The order details page showed the courier, tracking and dates. Order 59 had delivery attached from `/orders` and was cancelled after packing. Order 60 confirmed the delivery note after checkout and was cancelled from `/deliveries`. The queue fit a 390px viewport. Gateway-paid deliveries and the Return to store action were not exercised in the browser.

### Manage Lots sorting and filters

2026-12-28. Dashboard `eaf3498` plus the changes later committed on 2026-12-28. `npx vitest run src/features/lots` passed 11 tests, including `lotSort.test.ts`. `npm run typecheck` and scoped ESLint passed.

Chrome on `/manage-lots` reordered groups in both directions for every sortable column, and lots inside Designer Hair Clips followed the Total sort. The filters opened on Kavya Retail Business and Kavya. Search, clearing and reselecting the store, and Clear all filters from `/manage-lots?product=58` worked.

### Manage Lots product link

2026-12-28. Dashboard `eaf3498` plus the changes later committed on 2026-12-28. `npm run typecheck` and scoped ESLint passed. Chrome on `/manage-lots?product=58` selected Black Bead Chains and showed only its lot. Choosing All products restored all 77 groups.

### Store catalog and inventory tabs

2026-12-28. Dashboard `eaf3498` plus the changes later committed on 2026-12-28. `npx vitest run src/components/store/tabs src/features/store` passed 15 tests. `npm run typecheck` and scoped ESLint passed.

Chrome on `/store/1` showed 77 products with live stock, 6 services with 11 bookings, and 77 inventory rows totaling 2,016 units. Inventory filtering and sorting worked. View opened `/product/1`, service Edit opened the Edit Store Service form, and View lots opened the matching product in Manage Lots. All three tabs fit a 390px viewport.

### Product lot count

2026-12-28. Dashboard `eaf3498` plus the changes later committed on 2026-12-28. `npm run typecheck` and scoped ESLint passed. Chrome on `/store-offered-products` showed counts for 77 products totaling 79 lots, matching Manage Lots. Designer Hair Clips showed 2 in table and grid views, the count opened `/manage-lots?product=4`, and `/product/4` showed 2 lots.

### Manage Lots group summary

2026-12-28. Dashboard `eaf3498` plus the changes later committed on 2026-12-28. `npx vitest run src/features/lots src/features/storeOfferedProduct` passed 10 tests, including `lotGroupSummary.test.ts`. `npm run typecheck` and scoped ESLint passed.

Chrome on `/manage-lots` showed Designer Hair Clips with 124 total, 1 sold, 123 remaining, MRP 74.99 – 120.00 and selling price 50.00, matching its two lots and `/product/4`. The group purchase cost icon opened its dialog without expanding the row. The edit price and price history icons opened their dialogs. The product detail Lots tab showed the same compact price cell, and a 390px viewport kept the table horizontally scrollable. No price was saved, so the group price refresh after a save was not run live. No empty or out-of-stock group existed in the Kavya data.

The combined Cost & sales dialog showed Black Hair Pins at ₹336.00 purchase cost and ₹32.00 received. Designer Hair Clips listed both lots' costs and ₹64.00 received, and a lot without sales showed ₹0.00. `/product/4` opened the same dialog. The focused lot tests then passed 11.

### Live store page tabs

2026-12-28. Dashboard `eaf3498` plus the changes later committed on 2026-12-28. `npx vitest run src/components/store/tabs src/features/store src/features/promotions` passed 10 tests. `npm run typecheck` and scoped ESLint passed.

Chrome on `/store/1` no longer showed Expenses or Suppliers. Alerts showed 4 items: unpaid pickups 33, 42 and 43 and booking 11 awaiting acceptance. View appointments opened the full appointment list with booking 11. Promotions listed `PONGAL20` as DRAFT, matching `/promotions`, and the New and Edit forms opened and cancelled. No promotion was saved.

### Store appointments tab

2026-12-28. Backend `165774b` and dashboard `eaf3498` plus the changes later committed on 2026-12-28. `npx vitest run src/components/store/tabs/StoreAppointments.test.tsx` passed 3 tests. `npm run typecheck` and scoped ESLint on the changed store files passed. Backend `Booking*Test` passed 9 tests.

Chrome on `/store/1` previously showed no-show booking 3 as scheduled with Approve and Cancel. After the change it showed `CUSTOMER_NO_SHOW` with no actions, and today's counts were 1 appointment and 1 no-show. All Dates listed the 11 bookings with the same dates and statuses as `/bookings`. Booking 11 offered Accept and Cancel, and the Scheduled filter left only booking 11. The list fit a 390px viewport, and Open Bookings opened `/bookings`. No booking status was changed live.

### Webhook status ordering

2026-12-28. Backend `165774b` plus the changes later committed on 2026-12-28. `.\mvnw.cmd -q "-Dtest=biz.craftline.server.feature.paymentmanagement.**.*Test" "-DargLine=-javaagent:C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar" test` passed 34 tests. `WebhookControllerTest` covers ignored late failure, authorization and failed-refund events, refund progression, an unpaid Stripe session and a capture after a failure. `PaymentOrderSyncServiceTest` covers a failed attempt leaving a paid order paid. The local backend reported UP. An unsigned local webhook was accepted because development skips verification when the secret is a placeholder. No provider-signed webhook was run.

### Gateway confirmation guard

2026-12-28. Backend `165774b` plus the changes later committed on 2026-12-28. `.\mvnw.cmd -q "-Dtest=biz.craftline.server.feature.paymentmanagement.**.*Test,OrderServiceImplTest" "-DargLine=-javaagent:C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar" test` passed 74 tests. `PaymentServiceImplTest` covers a pending confirm leaving the payment pending and Razorpay and Stripe verification refusing refunded payments. The local backend restarted and reported UP. An unauthenticated confirm request returned 401. No live gateway payment was run.

### Owner GST screens and service pricing

2026-12-28. Root `92d66df`, backend `165774b` and dashboard `eaf3498` plus the changes later committed on 2026-12-28. `.\mvnw.cmd -q "-Dtest=GstComplianceServiceTest,GstRulesTest,OrderCatalogPriceResolverTest,OrderServiceImplTest,PromotionControllerManualPermissionTest,CustomerCatalogTest,BookingCompletionInvoiceServiceTest,InvoiceServiceImplUnitTest,InvoicePdfServiceTest" "-DargLine=-javaagent:C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar" test` passed 83 tests. Dashboard `npm run typecheck` and `npx eslint src/features/gst` passed.

Chrome as the Kavya owner opened the GST tab on `/business/101`. Saving Regular without a GSTIN first showed `Request failed with status code 400`. After the fix it showed `A regular taxpayer needs a GSTIN`. An invalid GSTIN showed `Enter a valid 15-character GSTIN`, and Unregistered without an enrolment number showed `An unregistered seller needs a GST enrolment number`. `/gst-settings` denied the owner because it requires SYSTEM_ADMIN. The product and service forms showed HSN or SAC, tax classification and default GST treatment. A POS cart with one product, four services and Hair Care Combo reached a server preview of ₹1,294.00 with ₹0.00 GST, matching the cart. The cart was cleared and no order was placed. `/invoices` listed 7 invoices. No GST values were saved.

Not checked: platform GST settings as SYSTEM_ADMIN, a taxed sale and its invoice PDF, and customer purchase history after V57. The available customer test password was rejected.

### Lot receipts and prepaid booking cancellation

2026-12-28. Root `92d66df`, backend `165774b` and dashboard `eaf3498` plus the changes later committed on 2026-12-28. `.\mvnw.cmd -q "-Dtest=LotSalesQueryTest,ProductLotControllerTest,CustomerAppServiceTest,PackageContentsJsonTest,InvoicePdfServiceTest,OrderServiceImplTest" "-DargLine=-javaagent:C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar" test` passed 67 tests. Dashboard `npm run typecheck` and `npm run lint` passed, and `CustomerShop.test.tsx` passed 10 tests.

Chrome on Kavya as the owner opened `/manage-lots`. Hair Rubber Bands received ₹165.00 from `7x25 (-10 discount)`, up from ₹90.00 because pickup-completed order 55 (₹75.00) is now counted. Tic-Tac Hair Clips lot `KAVYA-tic-tac-hair-clips` received ₹280.96: `3x35 (-5 discount)` ₹100.00, `4x33.41 (-6.68 discount)` ₹126.96 from package orders 5 and 6, and `2x30 (-6 discount)` ₹54.00. Lot `fgfghg` stayed at ₹30.00. Product Details for product 2 showed the same amounts. Order 6 still listed its package contents. No test records were created.

The new `unitPrice` snapshot on a fresh package sale and the prepaid-booking message in the live customer app were covered by automated tests only.

### Context refresh

2026-12-28. Checked Git state in root `92d66df`, backend `165774b` and dashboard `eaf3498`. Application source was clean, and only backend `logs/app.log` was modified. Inspected routes, controllers, lifecycle status helpers and migrations V44 through V57. No tests or browser checks were run for this documentation refresh. MySQL was listening on 3306. Backend 9090 and dashboard 5173 were stopped.

The 2026-12-27 checks below were run on the working trees that were later committed as backend `165774b` and dashboard `eaf3498`. Checks recorded before the lifecycle change quote the pre-V57 status names.

### Salon staff availability

2026-12-28. Root 92d66df, backend 165774b and dashboard eaf3498 plus pending delivery, online-booking, shared-module and salon staff source. `.\mvnw.cmd "-DargLine=-javaagent:C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar" "-Dtest=StaffAvailabilityServiceTest,StoreHoursTest,FlywayMigrationHistoryTest,RbacSeedDataConsistencyTest,CustomerAppServiceTest,BookingVisitServiceTest" test` passed 17 tests. Dashboard `npm test` passed 171 tests. `npx tsc --noEmit` and scoped ESLint on the scheduling and customer booking files passed. Local MySQL `clapp` applied V62 at 09:27:55. Restart validated 62 migrations, reported schema `clapp` at version 62, and `/actuator/health` returned UP. Unauthenticated GET `/api/shared/stores/1/rota` and `/api/customer-app/slots` returned 401. Temporary setup activated Meat Cutting Service on NVC, Karmanghat with duration 30, created a BUSINESS_OWNER, a CASHIER scoped to store 1, and a CUSTOMER linked to that store, and enabled customer employee choice. Baseline customer slots for 2026-12-29 listed 09:00 through 17:30, and 10:00 listed both employees. A Tuesday 10:00-12:00 shift for the owner left 10:00, 10:30, 11:00 and 11:30, with only the owner free at 10:00. A Tuesday 12:00-18:00 shift for the cashier restored 10:00 through 17:30. Mapping only the owner to Meat Cutting Service left 10:00, 10:30, 11:00 and 11:30. Owner leave on 2026-12-29 emptied the slots. Chrome signed in the temporary owner on localhost:5173. `/scheduling` listed Salon Owner Verify · Tuesday 10:00-12:00, Salon Staff Verify · Tuesday 12:00-18:00, Salon Owner Verify · leave 2026-12-29 · Salon verify leave, and Meat Cutting Service checked for the owner and unchecked for the cashier. Remove cleared the leave row. Booking staff 8 at 14:00 returned 400. Booking staff 7 at 10:00 wrote booking 6. The temporary customer signed in. Meat Cutting Service for 2026-12-29 listed 10:30, 11:00 and 11:30. Request appointment wrote booking 7 at 10:30 with Store will assign. My bookings showed both BOOKING_PLACED rows. Temporary users, customer, memberships, profiles, shifts, leave, eligibility, bookings and notification rows were removed. Service 1 returned to business_id NULL and duration 2. Offering 1 returned to status 0. Store 1 returned customer employee choice to off. Salon tables, bookings and customers returned to 0. The dashboard returned to the sign-in page. Audit rows from the verification writes were left in place. Professional-specific pricing, add-ons, rebooking and visit feedback were not part of this slice.

### Shared modules

2026-12-28 follow-up. Same revisions plus pending delivery, online-booking and shared-module source. `.\mvnw.cmd "-DargLine=-javaagent:C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar" "-Dtest=StoreHoursTest,FlywayMigrationHistoryTest,RbacSeedDataConsistencyTest,CustomerAppServiceTest" test` passed 10 tests. Dashboard `npm test` passed 171 tests. `npx tsc --noEmit` and scoped ESLint on the shared-module files passed. Restart validated 61 migrations and `/actuator/health` returned UP. Temporary setup registered SN-TRANSFER-1 on Karmanghat offering 1, offered Chicken at LBNagar as product 900003, created a CUSTOMER linked to store 1 and a BUSINESS_OWNER scoped to stores 1 and 2. Chrome signed in that owner and transferred SN-TRANSFER-1 to store 2. Karmanghat then listed no serial. Find on SN-TRANSFER-1 showed REGISTERED, TRANSFERRED_OUT To store 2 and TRANSFERRED_IN From store 1. Switching to NVC, LBNagar listed SN-TRANSFER-1 AVAILABLE · product 900003. The temporary customer booked Meat Cutting Service for 2026-12-29 10:00. Staff accepted and confirmed booking 5. A backend restart ran the reminder job after two minutes. MySQL stored REMINDER Appointment reminder Tomorrow at 10:00. Customer Updates listed Appointment reminder Tomorrow at 10:00, Booking confirmed and Booking received. Temporary users, customer, membership, serial, booking, notification and LBNagar offering 900003 were removed. Service 1 returned to business_id NULL and duration 2. Offering 1 returned to status 0. Shared-module tables, bookings and customers returned to 0. The dashboard returned to the sign-in page. Audit rows from the verification writes were left in place.

2026-12-28. Root 92d66df, backend 165774b and dashboard eaf3498 plus pending delivery, online-booking and shared-module source. `.\mvnw.cmd "-DargLine=-javaagent:C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar" "-Dtest=StoreHoursTest,FlywayMigrationHistoryTest,RbacSeedDataConsistencyTest,CustomerAppServiceTest" test` passed 10 tests. Dashboard `npm test` passed 171 tests. `npx tsc --noEmit` and scoped ESLint on the shared-module files passed. Local MySQL `clapp` applied V61 at 03:19:45. Restart validated 61 migrations, reported schema `clapp` at version 61, passed Hibernate validation and `/actuator/health` returned UP. Unauthenticated GET `/api/shared/stores/1/quotes` and `/api/customer-app/notifications` returned 401. Temporary API setup registered serial SN-VERIFY-1 on offering 1, created quote Q-1-1 for ₹200.00 with a ₹50.00 deposit, sent it, opened job Verify intake, saved a ₹150.00 estimate, held 2099-03-02 10:00 and joined the waitlist. Customer hours returned 09:00-18:00. The customer approved the quote and estimate. Staff recorded the cash deposit as DEPOSIT_PAID 50.00 and reserved the serial. Chrome signed in the temporary owner on localhost:5173. Navigation listed Scheduling, Job cards, Quotes, Serials and Branch reports. `/scheduling` showed Hours window 09:00:00 – 18:00:00. Offer slot wrote the waitlist row OFFERED. `/quotes` listed the deposit and balance actions. `/serials` listed Sell and History for the reserved serial. `/job-cards` listed estimate, start, ready and handover actions. `/branch-reports` showed NVC, Karmanghat with Orders 0, Sales 0, Bookings 0, Open jobs 1 and Quotes 1. The temporary customer signed in. Updates showed 5 notices, Q-1-1 v1 DEPOSIT_PAID balance 150, Verify intake APPROVED estimate 150, and waitlist 2099-03-02 11:00 OFFERED. A first catalog load failed because the temporary customer row had NULL loyalty_points; that row was corrected and reload cleared the error. Temporary users, customer, membership, serial, quote, job, waitlist, hold and notification rows were removed. Shared-module tables returned to 0. Customers returned to 0. The dashboard returned to the sign-in page. Audit rows from the verification writes were left in place. Serial transfer between branches and a live booking reminder were not exercised in this pass. LBNagar stayed outside the temporary owner store scope.

### Online/remote booking

2026-12-28. Root 92d66df, backend 165774b and dashboard eaf3498 plus pending delivery and online-booking source. `.\mvnw.cmd "-DargLine=-javaagent:C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar" "-Dtest=VisitLocationsTest,BookingVisitServiceTest,CapabilityEngineTest,CustomerCatalogTest,CustomerAppServiceTest" test` passed 20 tests. Dashboard `npm test` passed 171 tests, including the ONLINE appointment, confirmed meeting-link and session-status cases. `npx tsc --noEmit` and scoped ESLint on the online-booking files passed. The previous backend process applied Flyway V60 at 01:20:53. Restart validated 60 migrations, reported schema `clapp` at version 60, passed Hibernate validation and `/actuator/health` returned UP. Unauthenticated GET `/api/customer-app/shop` returned 401. Chrome at localhost:5173 opened `/login` and redirected `/manage-services` to sign-in.

2026-12-28 follow-up. Same revisions plus pending delivery and online-booking source. Temporary Chrome setup set Meat Cutting Service to ONLINE, duration 30 and amount 500, activated offering 1 on NVC, Karmanghat, created a CUSTOMER linked to store 1 and a BUSINESS_OWNER membership, then signed in on localhost:5173. Customer Services listed Meat Cutting Service at NVC, Karmanghat with Online visit type and no home address. Booking 2026-12-29 10:00 created booking 1. Customer bookings showed Meat Cutting Service · BOOKING_PLACED, 2026-12-29 10:00 · Online, NVC, Karmanghat · 30 min, with no meeting link. MySQL stored BOOKING_PLACED, location_type ONLINE, address NULL and meeting_link NULL. The temporary owner opened `/bookings` on NVC, Karmanghat. Booking #1 showed ONLINE and BOOKING_PLACED. Accept wrote BOOKING_ACCEPTED. Saving `https://meet.verify.clapp.local/booking-1` stored that meeting_link. The customer reloaded the accepted booking and still saw no meeting link. Confirm wrote BOOKING_CONFIRMED. The customer then showed `Meeting: https://meet.verify.clapp.local/booking-1`. Staff Start session, Session in progress and Complete session wrote SESSION_INITIATED, SESSION_IN_PROGRESS and SESSION_COMPLETED. Complete session also created order 4 COMPLETED ₹500.00, payment_info 4 PAYMENT_COMPLETED CASH and Invoice #1. Close booking wrote BOOKING_CLOSED. Temporary users 105, 106 and 107, customer 4, membership 2, booking 1, booking_service 1, order 4, payment 4, invoice 1 and seller notifications 9-19 were removed. Service 1 returned to business_id NULL, visit_location STORE and duration 2. Offering 1 returned to status 0 and STORE. Offerings 2 and 3 stayed status 0 STORE. Customers, bookings, orders, payments, invoices and memberships returned to 0. The dashboard returned to the sign-in page. Audit rows from the verification writes were left in place. Staff New Booking, pay-now ONLINE cash, starting a session with no meeting link, and subscription ONLINE booking were not exercised in that pass.

2026-12-28 staff follow-up. Same revisions plus pending delivery and online-booking source. Temporary Chrome setup again activated Meat Cutting Service as ONLINE on NVC, Karmanghat and signed in a temporary BUSINESS_OWNER on localhost:5173. New Booking listed Online, showed Meat Cutting Service, and had no address field. Staff created walk-in customer Online Followup, chose Pay now, left the meeting link empty, and created booking 2 for 2026-12-29 11:00. The row showed ONLINE, BOOKING_PLACED and Paid at booking. MySQL stored location_type ONLINE, address NULL, meeting_link NULL, order 5 ORDER_ACCEPTED ₹500.00 and payment_info 5 PAYMENT_COMPLETED CASH. Accept, Confirm, Start session, Session in progress, Complete session and Close booking succeeded with the meeting link still empty. Completion reused order 5 as COMPLETED and attached Invoice #2. Staff then saved Flexible package Online Verify Care with Meat Cutting Service, 1 visit and ₹500.00, and recorded a cash sale to Online Followup. Active Subscriptions showed 1 left. New Booking for that customer selected Online Verify Care, hid Pay now, listed Meat Cutting Service · 1 left, and created booking 3 for 2026-12-30 12:00 ONLINE. MySQL stored subscription_id 1, seat 1 and order_item_id NULL. The expanded row showed no Paid at booking. Active Subscriptions then showed Meat Cutting Service 0 left. Temporary user 108, customer 5, membership 3, bookings 2 and 3, subscription 1, package 1, orders 5 and 6, payments 5 and 6, invoices 2 and 3 and seller notifications 20-35 were removed. Service 1 returned to business_id NULL, visit_location STORE and duration 2. Offering 1 returned to status 0 and STORE. Customers, bookings, orders, payments, invoices, packages and sold subscriptions returned to 0. The dashboard returned to the sign-in page. Audit rows from the verification writes were left in place. Customer self-service subscription ONLINE booking was not exercised in that pass.

2026-12-28 customer subscription follow-up. Same revisions plus pending delivery and online-booking source. Temporary Chrome setup again activated Meat Cutting Service as ONLINE on NVC, Karmanghat and signed in a temporary BUSINESS_OWNER on localhost:5173. Staff created walk-in customer Online Sub Customer, saved Flexible package Online Sub Care with Meat Cutting Service, 1 visit and ₹500.00, and recorded a cash sale. Active Subscriptions showed subscription #2, seat #1 and Meat Cutting Service 1 left. Create login saved a customer seat login. That customer signed in on localhost:5173, opened Subscriptions, chose Online, saw Meat Cutting Service · 1 left, and booked 2026-12-29 10:00. My bookings showed Meat Cutting Service · BOOKING_PLACED, 2026-12-29 10:00 · Online, NVC, Karmanghat · 30 min, with no meeting link and no cash due. Purchases stayed at 1. Subscriptions then showed Meat Cutting Service 0 left. MySQL stored booking 4 BOOKING_PLACED, location_type ONLINE, address NULL, meeting_link NULL, subscription_id 2, subscription_seat_id 2 and order_item_id NULL. customer_subscription_visit 2 was RESERVED. Entitlement remaining_visits stayed 1 while the reserved visit was open. Order 7 stayed the ₹500.00 subscription sale COMPLETED with payment_info 7 PAYMENT_COMPLETED CASH. No second order or payment was created for the visit. Temporary users 109 and 110, customer 6, membership 4, booking 4, booking_service 4, subscription 2, package 2, order 7, payment 7, invoice 4 and seller notifications 36-40 were removed. Service 1 returned to business_id NULL, visit_location STORE and duration 2. Offering 1 returned to status 0 and STORE. Customers, bookings, orders, payments, invoices, packages and sold subscriptions returned to 0. Users returned to 5. The dashboard returned to the sign-in page. Audit rows from the verification writes were left in place. Staff progress of this customer-placed subscription visit through BOOKING_CLOSED was not repeated.

### Customer home delivery

2026-12-28. Root 92d66df, backend 165774b and dashboard eaf3498 plus pending delivery source. `.\mvnw.cmd "-DargLine=-javaagent:C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar" "-Dtest=OrderServiceImplTest,CustomerCatalogTest,CustomerAppServiceTest,CapabilityEngineTest,FlywayMigrationHistoryTest,OrderControllerTest" test` passed 64 tests. Dashboard `npm test` passed 168 tests, including the CustomerShop cash delivery case. `npx tsc --noEmit` and scoped ESLint on the delivery files passed. Local MySQL `clapp` was at Flyway V18 with NVC Karmanghat and LBNagar, 0 customers and 0 orders. Backend start applied V19 through V58, then failed Hibernate validation because `customers.total_spent` was DOUBLE. V59 changed that column to DECIMAL(12,2). Restart applied V59, Hibernate validation passed, and `/actuator/health` returned UP. Vite served the sign-in page on localhost:5173. Unauthenticated GET `/api/customer-app/shop`, POST `/api/customer-app/delivery` and POST `/api/customer-app/delivery/cart` returned 401. Temporary Chrome setup activated Chicken on NVC Karmanghat at ₹250.00, created a CUSTOMER account and a store owner membership, then signed in on localhost:5173. The shop listed Chicken at NVC, Karmanghat with Pickup or delivery. Home delivery with address 12 Verify Street created Order #1. Purchases showed ORDER_ACCEPTED and Home delivery · Pay cash on delivery. MySQL stored customer_delivery true, PAYMENT_PENDING CASH, and stock available 99 blocked 1. The temporary owner opened `/orders` on NVC, Karmanghat. Order #1 showed Order accepted, PAYMENT_PENDING · CASH, Deliver to 12 Verify Street and Cash received on delivery. Record cash wrote PAYMENT_COMPLETED. Complete wrote DELIVERED. Orders then showed Delivered 1. MySQL stored DELIVERED, PAYMENT_COMPLETED 250 and inventory available 99 sold 1. Customer purchases reloaded as DELIVERED and Home delivery · PAYMENT_COMPLETED. `/capabilities` on NVC, Karmanghat showed Customer home delivery Inheriting Enabled. SellerCart cart delivery and an unlinked second store were not exercised: NVC LBNagar had no active priced offering. Temporary customer, staff, order, payment, delivery, notification, price and reservation rows were removed. Offering 1 returned to status 0, business_product 1 business_id returned to NULL, inventory and lot returned to 100 available and 0 sold, and the dashboard returned to the sign-in page. Audit rows from the verification writes were left in place. The earlier Kavya V57 rows remain absent.

2026-12-28 follow-up. Same revisions plus pending delivery source. Temporary Chrome setup again activated Chicken on NVC Karmanghat at ₹250.00 and added a temporary Mutton offering on NVC LBNagar at ₹280.00 with stock 20. A CUSTOMER linked only to Karmanghat signed in on localhost:5173. The shop listed Chicken as Pickup or delivery with Order for pickup, and Mutton at NVC, LBNagar as Home delivery with Order for delivery. Cart checkout for Chicken switched fulfillment to Home delivery, entered 12 Verify Street and created Order #2. Purchases showed ORDER_ACCEPTED and Home delivery · Pay cash on delivery. MySQL stored customer_delivery true, PAYMENT_PENDING CASH, address 12 Verify Street and Karmanghat stock available 99 blocked 1. Order for delivery on LBNagar Mutton created Order #3 for ₹280.00. MySQL stored a second store customer for LBNagar with the same user and phone and email NULL, plus LBNagar stock available 19 blocked 1. Temporary orders, customers, user, offerings, lots, prices and reservation rows were removed. The original four NVC offerings returned to status 0, catalog business_id values returned to NULL, Karmanghat stock returned to 100 available, and the dashboard returned to the sign-in page. Audit rows from the verification writes were left in place. Staff cash and Complete were not repeated on Orders #2 and #3.

### Lifecycle and payment statuses

2026-12-27. Root cb8cd2e, backend 2cc33e8 and dashboard 4773dcc plus pending lifecycle source. `.\mvnw.cmd "-DargLine=-javaagent:C:/Users/Shiva/.m2/repository/net/bytebuddy/byte-buddy-agent/1.14.8/byte-buddy-agent-1.14.8.jar" "-Dtest=OrderServiceImplTest,InvoiceServiceImplUnitTest,CustomerAppServiceTest,BookingVisitServiceTest,OrderControllerTest,PaymentServiceImplTest,WebhookControllerTest,StoreControllerTest,BookingCompletionInvoiceServiceTest,LotSalesQueryTest" test` passed 110 tests. Dashboard `npm test` passed 167 tests. `npm run typecheck` and scoped ESLint on the status files passed. Local backend restart applied Flyway V57. MySQL then stored order 52 as READY_FOR_PICKUP with PAYMENT_COMPLETED, order 53 as CANCELLED with PAYMENT_PENDING, booking 11 as BOOKING_PLACED, and payment_info as PAYMENT_COMPLETED 16 and PAYMENT_PENDING 6. Chrome at localhost:5173 signed in as the Kavya owner opened `/orders`. Tabs showed All 21, Order placed 0, Order accepted 1, Ready for pickup 4, Pickup completed 1, Completed 12, Delivered 0 and Cancelled 3. Order 52 listed PAYMENT_COMPLETED · CASH and Ready for pickup, and expanded with Complete and disabled Refund cash and cancel. POS Orders listed READY_FOR_PICKUP with PAYMENT_PENDING and Record cash on 33/42/43, and READY_FOR_PICKUP with PAYMENT_COMPLETED and Complete order on 52. `/bookings` listed BOOKING_PLACED 1, SERVICE_COMPLETED 8 and CANCELLED 1. Booking 11 expanded with Accept and Cancel. Completed home booking 10 showed Close booking, Invoice and View invoice. No order or booking status was changed. Customer purchase history was not rechecked in this pass. Home delivery was later implemented. Online/remote booking status names existed on the enums before the ONLINE location slice.

### Orders list filters

2026-12-27. Root cb8cd2e, backend 2cc33e8 and dashboard 4773dcc plus pending order list source. `npx vitest run src/features/orders/orderListFilters.test.ts src/features/orders/pages/PickupRefund.test.tsx src/common/OperationalControls.test.tsx` passed 6 tests. `npx tsc --noEmit` and scoped ESLint on the order filter files passed. Chrome at localhost:5173 signed in as the Kavya owner opened `/orders`. All time listed 21 of 21 starting at Order #57 on 12/27/2026 and ending at Order #1 on 12/24/2026. Today showed 9 orders for 2026-12-27. Blocked on Today listed #54, #52, #43, #42 and #33. Yesterday 2026-12-26, Last week 2026-12-14 to 2026-12-20 and Last month 2026-11-01 to 2026-11-30 were empty. Last 7 days, This month and This year each listed 21. Custom range 2026-12-24 to 2026-12-25 listed 12, and Completed on that range listed 11 starting at #12. Status tabs showed Pending 0, Blocked 5, Completed 13 and Cancelled 3. Pending maps to CREATED. A 390px viewport kept the date select, status tabs and latest-first list. Expanding paid pickup 52 still showed Complete and disabled Refund cash and cancel. No order was created or changed.

### Walk-in pay-at-booking

2026-12-27. Root cb8cd2e, backend 2cc33e8 and dashboard 4773dcc plus pending booking payment source. `.\mvnw.cmd -q "-Dtest=BookingCompletionInvoiceServiceTest,OrderServiceImplTest,InvoiceServiceImplUnitTest" test` passed. Dashboard `npx tsc --noEmit` and scoped ESLint on `BookingManagementPage.tsx` passed. Chrome at localhost:5173 signed in as the Kavya owner. New Booking showed Pay after completion and Pay now for a walk-in. Walkin Verify, Alterations, 2027-01-12 16:00, Pay now created booking 25. The row showed Paid at booking. MySQL stored order 48 BLOCKED PAID ₹150.00 and no invoice. Confirm then Complete left booking 25 Completed with Invoice #19 on the same order 48. Walkin Verify, Alterations, 2027-01-13 17:00, Pay now created booking 26. Cancel left booking 26 Cancelled, cleared the order item, and set order 49 CANCELLED REFUNDED. Walkin Verify, Alterations, 2027-01-14 18:00, Pay after completion created booking 27 with no order. Complete then created order 50 and Invoice #20. After the completed pay-after row had been labelled Paid at booking, the page was changed to show that label only while a walk-in has an order item and no invoice. Reload of completed booking 27 showed Invoice #20 without Paid at booking. A later Pay now booking 28 showed Paid at booking while pending, then Cancel refunded order 51. Owner Delete stayed disabled, so cleanup used SQL. Bookings returned to 11, booking_service to 13, orders to 16 and invoices to 7. Inbox tables were emptied. Audit rows from the verification writes were left in place. No CUSTOMER_SERVICE_REP account is assigned on this database, so a live CSR completion was not run. Unit tests cover booking cash, booking completion, booking invoice and prepaid refund permissions.

### Dashboard audit view

2026-12-27. Dashboard 4773dcc plus `src/features/audit`. `npx vitest run src/features/audit/pages/AuditEventsPage.test.tsx src/components/shell/DashboardShell.test.tsx` passed 4 tests. Typecheck and scoped ESLint passed. Chrome at localhost:5173 signed in as the Kavya owner opened `/audit-events` from Access. The table listed AUTH_LOGIN, booking creates and status changes from the pay-at-booking verification, and earlier POS and catalog writes. Changing Limit to 100 loaded 100 rows. Isolated V39 upgrade remains untested.

### Seller inbox

2026-12-27. Dashboard 4773dcc plus src/components/shell/{SellerAlerts.tsx,SellerAlerts.test.tsx,sellerInbox.ts}. Backend 2cc33e8 with V55 already applied on main clapp. `npx vitest run src/components/shell/SellerAlerts.test.tsx` passed 3 tests. `npm run typecheck` and scoped ESLint on the three files passed. Chrome at localhost:5173 signed in as the Kavya owner. Empty inbox showed 0 unread. Temporary walk-in booking 24 created an inbox row. The bell toasted New booking #24 and showed 1 unread. Reload kept 1 unread. Opening the panel listed the alert, marked it READ and dropped the badge to 0. Reload kept the read alert. Clear all marked it CLEARED and the panel showed No new updates. Reload kept it hidden. Booking 24, its booking_service row and the inbox tables were removed. Bookings returned to 11 and booking_service to 13. Orders page still listed 15 orders with the same empty bell. Owner Delete stayed disabled, so cleanup used SQL. Audit rows 950-953 from the login, booking create and two inbox updates were left in place.

### Business capabilities

2026-12-27. Root cb8cd2e, backend 2cc33e8 and dashboard 4773dcc plus working changes. Chrome at localhost:5173 signed in as the Kavya owner opened Organization → Business capabilities. Store Kavya listed all seven switches as Inheriting Enabled and Maximum booking duration as Inheriting No additional limit. Business · Kavya Retail Business showed Inheriting each store's type default. Lot management was set to Disabled and saved. Lots left the sidebar and `/manage-lots` showed `This feature is disabled in this workspace. Select another store to continue.` Reload kept Disabled. Inherit restored Lots, and `/manage-lots` opened again. Duration 30 saved as Saved override · 30 min. Clearing the field and saving returned Inheriting No additional limit. A 390px viewport showed the same inherited defaults, including the duration control, and mobile navigation still listed Lots. Reload after restore kept the inherited defaults. No lot or duration override remains on Kavya. Booking create was not retried against the temporary 30 minute cap. Hosted CI, staging and production rollout remain untested.

2026-12-27. Root cb8cd2e, backend 2cc33e8 and dashboard 4773dcc plus working changes. Offline Maven test on isolated source copy with CapabilityEngineTest, MeContextControllerTest, OrderControllerTest, CustomerAppServiceTest, BookingVisitServiceTest, UserScopeResolverTest, SellerPushTest, PackagesOfferedByStoreServiceImplTest, ProductLotServiceImplTest, BookingDetailsServiceImplTest and OrderServiceImplTest selector. 105 tests passed. V56 exercised in embedded H2. Dashboard npm test passed 159 tests including CapabilitySettings.test.tsx, npm run typecheck, scoped ESLint and npm run build passed with chunk warning.

Local V54 MySQL backup restored into an isolated copy. Ran V55 and V56 SQL directly, all 101 original table contents matched by ordered dump hash and overrides were empty. Started isolated API with schema validation. Temporary owner for business 151 verified defaults, business POS off, store 51 on, store 52 off, cross-store order denied, reset, forbidden sibling, other tenant and type changes, duration validation, disabled destinations and 14 successful change audit rows. Removed copy and temporary server. Main local database later applied Flyway V55 and V56.

### Seller Web Push

Port 5173 on the same V54 working tree registered the temporary read-only store 51 seller via Chrome. Browser notification timestamps for control order 46 and booking 22 were under two seconds after creation. Control delivery confirmed and all temporary records removed. Chrome site permission retained, no active seller subscription. All 20 table contents matched baseline. Full Chrome exit verified on Windows at localhost port 5173. Order 47 and booking 23 arrived about 4.3 seconds after restart. No immediate delivery while Chrome was fully exited. Site permission retained, test subscription removed, 20 table contents matched baseline. Chrome process count zero at event creation 09:55:53 UTC and on repeated checks. Earliest restarted process 09:56:28.992 UTC. Notification timestamps were 09:56:33.322 and 09:56:33.342 UTC. Same V54 revisions as below.

V54 and persistent local development signing keys active. Chrome recorded order and booking notifications with the dashboard backgrounded and closed on localhost port 5174 using the main backend. Port 5173 retains its own permission. Temporary data removed. Root a9739f4, ClappN 09d8898 plus sellerpush, .gitignore and application-dev.properties optional key import. Dashboard 7c69fd5 with existing Web Push changes. Restored V53 backup and confirmed 99 tables and matching data digest before the Maven build and restart. Flyway V54 succeeded with five triggers. QA seller at store 51 received background order 44 and booking 20, then order 45 and booking 21 with all test-origin tabs closed. Checked Chrome service worker getNotifications via temporary local read-only page. Browser stayed running. Removed registration and verified worker absent, removed test page, extra server and fixtures. Data digest across 20 tables matched baseline.

Earlier isolated checks before activation. Root a9739f4, ClappN 09d8898 plus pom.xml, sellerpush classes, SellerPushTest and V54__seller_web_push.sql. Dashboard 7c69fd5 plus public/seller-push.js, src/components/shell/{SellerAlerts,SellerPushControl,pushDevice,sellerPushWorker.test}, tokenStorage, axiosHttpClient and vitest.config.ts. Isolated Maven -Dtest=SellerPushTest test passed 3 tests. Dashboard npm test passed 157 tests across 52 files. Typecheck and build passed with a build chunk warning. Scoped ESLint reported no errors, vitest.config.ts ignored. Isolated MySQL applied all five triggers. A synthetic order and booking plus status and payment changes queued five expected messages, unrelated updates and the other store were silent. Rollback emptied the queue. Local API accepted a synthetic device, rejected a mismatched store with 403 and removed the device. Chrome reached the local permission prompt and dismissal kept the control available. No notification permission granted, no claim of provider or OS delivery. Stopped isolated services and verified test schema absent.

### Seller alerts and subscription visits

Seller alerts and subscription redemption checked in local Chrome. All 21 checked tables matched after cleanup. Dashboard 7c69fd5 plus src/components/shell/{ShellHeader.tsx,SellerAlerts.tsx,SellerAlerts.test.tsx,sellerAlerts.css} and features/{orders/hooks/useOrders.ts,bookings/hooks/useBookings.ts} under src. Local ClappN 09d8898 plus pre-existing changes. CustomerAppPage, BookingManagementPage, SubscriptionBookingService and BookingCompletionInvoiceService verified using Guest and Incognito. At Hitech City the first booking held one of two haircuts. Completion without a subscription invoice failed and preserved the reservation. A synthetic local sale with an invoice enabled staff completion. The first visit was CONSUMED once. The second reservation disabled haircut at zero. Customer cancellation marked it RESTORED and one available haircut persisted after reload. Seller received sale and booking notifications, including completion and cancellation, followed orders and bookings links and cleared history. Staff store label fell back to Store #51 for restricted staff. No actual payments. Dashboard npm test passed 151 tests in 50 files, npm run typecheck and npm run build passed, and scoped ESLint passed for the shell components and new test.

### Responsive marketplace

Responsive Clapp marketplace verified in desktop Chrome and a 390px Chrome viewport. Test records removed and 24 tables matched their pre-test contents. Dashboard 7c69fd5 with local changes in src/features/customerApp/pages/{CustomerAppPage.tsx,CustomerShop.tsx,marketplace.css,CustomerShop.test.tsx} and src/components/ThemeProvider.tsx. Local ClappN 09d8898 plus existing changes. Scoped ESLint, npm run typecheck, npm run build (chunk warning) and npm test (149 tests across 49 files) passed after narrowing the West assertion to a button. Chrome covered search, multi-brand and category filters, price, rating, duration, visit type, availability, sorting, wishlist, seller pages and rating update. Two offers grouped, two units at INR 130 reserved only at Banjara Hills. Pickup history survived reload. Service stayed in cart and both store and home booking requests appeared. Rechecked 18 grouped results, empty subscriptions and logout at 390px. Active subscription verified in desktop Chrome and a 390px viewport. All 11 checked tables matched after cleanup. Same local revisions. CustomerAppPage and CustomerAppService.toSubscriptionView showed the Hitech City plan, active dates, assigned seat and accepted terms even with a different current template. Two remaining haircuts and unlimited styling selectable, zero washes disabled. Home hid all three store-only benefits. No booking submitted. Initial test customer lacked loyalty_points, causing an ORM error. Initialized test balances and verified no local customers missing points or order count. Physical device untested.

## Customer marketplace

Root a9739f4, ClappN 09d8898 and clapp-dashboard 7c69fd5 plus pending customer changes. Local backup before V53 and dev server restart. Maven OrderServiceImplTest and CustomerCatalogTest 46 passed. Dashboard npm test 148 passed across 49 files, typecheck and build passed. CustomerShop.test.tsx exercises seller selection from grouped aliases, category and store filters, service cart scheduling, seller history, rating changes and booking entry. Desktop Chrome Incognito on these checkout heads with local changes and V53 passed product category, store and availability filters, service search and location filters, seller search, grouped product and seller history. Temporary shopper had seeded completed order 37. Hitech City rating changed from 5 to 4 with one review after reload. Banjara Hills had no rating action on reserved order 38. Two combs at INR 130 totaled INR 260 with only Banjara stock blocked. Hitech offer INR 100. Cart appointment 14 in store and Request Booking appointment 15 at home both persisted pending after reload. Signed out. Ordered dump digest matched for 23 tables, separate temporary selling price verified absent.

Live local API with a temporary shopper linked to two stores returned 77 products and 59 services including legacy categories, 85 distinct product and 11 service category labels. Authenticated upload returned 200. A seller with no purchase and an unlinked seller both rejected rating attempts with 403. With a temporary completed order, 5 then 4 stars persisted as one rating averaging 4. Invalid 6 rejected. Two test products in a cart rejected a changed price with both stocks unchanged. Corrected pickup returned INR 300 with reservations of two and one. Customer history included the right store IDs. Cleanup including ratings, sessions and orders matched ordered data dumps across 22 tables.

## Paid pickup refund

2026-12-27. Root cb8cd2e, backend 2cc33e8 and dashboard 4773dcc plus pending order and customer source. Chrome at localhost:5173 signed in as Ramu, ordered one Hair Rubber Bands for pickup, and confirmed order 52 reserved at Kavya for ₹25.00. Purchases showed Reserved and Pay at pickup. The Kavya owner opened Orders, recorded ₹25 cash on order 52, and the row became PAID BLOCKED. Refund cash and cancel was visible and disabled, with title `You do not have permission for this action`. Profile listed BUSINESS_OWNER without `order.refund`. Employee Management listed Kavya owner, cashier Praveena and store manager Vinod. No CUSTOMER_SERVICE_REP account was present. Ramu reloaded purchases and saw order 52 Reserved, Store pickup · PAID. Refund confirmation, Keep order, Confirm cash returned, and the cancelled refunded customer row were not exercised. Order 52 remains paid and reserved.

Root a9739f4, ClappN 09d8898 and clapp-dashboard 7c69fd5 plus working changes including customer checkout. Local MySQL backup before Flyway V52. No legacy pickup rows locally. Maven test selection OrderServiceImplTest and CustomerCatalogTest passed 45 tests. npm run typecheck passed. npm test -- orders cashReceipt CustomerShop passed 32 tests including features/orders/pages/PickupRefund.test.tsx and features/customerApp/pages/CustomerShop.test.tsx.

Local Hitech City pickup 32 on port 9090. INR 200 due, INR 250 simulated cash received. Denied 403 without order.refund, then temporary scoped grant and success 200. Duplicate returned 400. Original tender retained. Refund 20000 minor units with timestamp and staff ID. Lot and inventory 3 available, 2 reserved, 0 sold to 5/0/0 with one unblock. Customer shop returned CANCELLED and REFUNDED. Removed temporary grant, test accounts, audit and transaction fixtures. Ordered data dumps of 21 tables matched. Chrome windows minimized or reported no foreground process. Live staff confirmation and customer rendering still pending.

## Pickup cancellation

2026-12-27. Root cb8cd2e, backend 2cc33e8 and dashboard 4773dcc plus pending order and customer source. Chrome at localhost:5173 signed in as Ramu and reserved one Black Hair Pins as order 53 for ₹20.00. Purchases showed Reserved and Pay at pickup. The Kavya owner opened Orders, expanded order 53, clicked Cancel, and accepted `Cancel this order and release its reserved stock?`. The row became CANCELLED PENDING. Reload kept cancelled 2 and blocked 4. Paid pickup 52 stayed PAID BLOCKED with Complete and disabled Refund cash and cancel, and no Cancel. Ramu signed in again, opened purchases, and saw order 53 CANCELLED and Store pickup · Cancelled. Reload kept that row. Cashier denial of Cancel was not retested in this pass. Order 53 remains cancelled. Order 52 remains paid and reserved.

Same heads as Staff pickup. Chrome Hitech City orders 30 and 31 each reserved one INR 100 comb. Cashier lacked order.update. Recording simulated cash on 31 left Complete only. OrderManagementPage.tsx and OrderController.java use order.update for cancellation. With temporary user-approved access, POST /api/orders/30/cancel succeeded. Removed grant immediately. Inventory went from 5 free to 3 free then 4 free, one still blocked, zero sold. Lot logged two blocks and one unblock. GET /api/customer-app/shop showed 30 CANCELLED/PENDING and 31 BLOCKED/PAID. OrderServiceImpl.java rejects paid cancellation. No cash refund. Chrome minimized repeatedly so authorized Cancel click and final customer display remain unverified. Cleaned fixtures and matched 20 table dumps.

## Staff pickup

Local Chrome, root a9739f4, ClappN 09d8898 and dashboard 7c69fd5 plus pending customer changes. Hitech City order 29 reserved two QA67 combs at INR 100 each. A store-scoped cashier could not record INR 199.99. Recording INR 200 enabled Complete. Store inventory and lot stayed at three available, two reserved and zero sold through payment. Completion moved both units to sold with three available and zero reserved. Reload showed PAID and COMPLETED without repeat actions. Fresh customer login showed one completed paid pickup and the correct line and total. Temporary accounts and sessions removed. Ordered dumps of 29 tables matched before and after.

## Customer browser verification

Root a9739f4, backend 09d8898 and dashboard 7c69fd5 with pending customer edits. Chrome Incognito customer login at Hitech City verified product and service searches, saving and removing both wishlist entries across reloads, order 28 reserved for pickup (two at INR 100, cash pending), store booking 12 and home booking 13. Home address required. BookingDetailsDTO now supplies appointmentDay using the scheduling calendar. CustomerAppPage history and reschedule forms showed Dec 29 at 10 AM and Dec 30 at 11 AM after reload, matching MySQL. Maven 57 targeted tests, npm test 143 tests, typecheck and targeted lint passed. Logged out and removed fixtures. Ordered dumps of 26 tables matched, temporary user and refresh token counts zero. Local backend UP on port 9090. Staff collection UI outside this check.

## Customer dashboard

Root a9739f4, ClappN 09d8898 and dashboard 7c69fd5 plus customer edits. 56 targeted Maven tests passed across customer, booking, pricing, order and access tests. CustomerShoppingIT passed separately with CUSTOMER_SHOP_IT=true and synthetic request scopes. V3 assumes pre-existing tables, so use a schema-only V50 baseline and migration history in clapp_customer_shop_test. Verified V51, wishlist, two-unit reservation, cash collection, completion, stock, both visit types and second-user isolation. Confirmed rollback and removed the isolated database. Dashboard npm test passed 142 including CustomerShop.test.tsx. Typecheck, targeted lint and production build passed. Live login and staff pickup browser check pending.

## Maven resource copying

ClappN 09d8898. Cleared Windows read-only flags on 56 generated main and two test resources in target. Offline Maven 3.9.9 with JDK 17 test-compile exited 0. Repeated process-resources passed (4 and 54 resources). Stopped the idle temporary test backend. No server restart or test execution.

## Individual price changes

Local Chrome and running API with checkout heads a9739f4, ClappN 09d8898 and dashboard 7c69fd5. QA65 cash orders 26 and 27, payments 22 and 23, invoices 17 and 16. Changed only lots 115/75 to 132/64, then only store prices 85/95 to 102/108, then only catalog 100 to 125 in MySQL. Restored and queried baseline between cases. Each time reread database and Chrome orders, payments, thermal receipts and PDF preview lines and totals. Hitech City retained INR 115 and Banjara Hills INR 75. Both sales originally used lot prices. Removed 35 rows and temporary dashboard override. Before and after 21-table dump hashes matched.

## Historical POS prices

Local Chrome, same revisions as two-store POS sales. QA64 Styling Comb, cash orders 24 and 25, invoices 15 and 14. Changed catalog 100 to 125, store 85/95 to 102/108 and lot 115/75 to 132/64 together in local MySQL. Reopened order lines, paid amounts, thermal receipts and invoice PDF previews retained INR 115 at Hitech City and INR 75 at Banjara Hills. New carts showed 132 and 64 and were cleared. Removed 35 rows. Ordered dumps of 21 tables matched SHA-256 895E81DFFD0DDF54D6BF22A4661E805AA5453A05BB61FD1EE659F81D82EF7757. Removed temporary localhost API override.

## Two-store POS sales

Local Chrome on the same revisions as POS price priority. QA63 Styling Comb catalog INR 100, store 85 and 95, lots 115 and 75. Exact cash, one unit each, completed in Orders. Hitech City order 22/payment 18/invoice 13 retained INR 115 and Banjara Hills 23/19/12 retained INR 75. Reopened under All accessible. Payment, thermal preview, PDF line and total and database matched. Zero change. Removed 35 test rows including 12 inventory and lot movements. Across 19 ordered table dumps only unrelated payment 17 changed from pending to paid INR 400 and was preserved. Restored Hitech City with empty cart.

## POS price priority

Local Chrome, root 7cdc543, ClappN cfbe0a7 and dashboard 4867f9c with pending store pricing changes. One temporary catalog product with one stocked lot per Express branch. Product card, one-unit line, subtotal and total matched at Hitech City and Banjara Hills respectively. Catalog only INR 100 and 100, store prices 85 and 95, then lot prices 115 and 75 with both other prices still set. Switched branches without reloading. Cleared carts without checkout and restored All accessible. Removed eleven temporary rows. Ordered data dumps of 13 tables including orders matched before and after.

## Store product selling price

Root 7cdc543, backend cfbe0a7 and dashboard 4867f9c plus pending changes. Offline Maven ran 28 targeted tests including ProductSellingPriceResolverTest and StoreItemPriceServiceIdorTest. Dashboard npm test passed 138 tests, lint, typecheck and build passed. Chrome Edit Product blocked INR 105 above MRP 99. Saving INR 85.50 removed the Hitech City warning immediately and after reload. Banjara Hills remained unpriced. MySQL confirmed one offering price and null catalog amount. Removed four temporary rows and matched nine table data dumps.

## Store edit warnings

Local Chrome, Express Hitech City under All accessible. Root 7cdc543, dashboard 4867f9c and backend cfbe0a7 with pending store offering changes. Used Edit Product to fill a blank name and separately select a priced base comb (INR 65). There is no direct selling price input in that form. Edit Service saved minimum 45, selling 125 and MRP 160. All three icons cleared on save and stayed clear after reload. Reopened the service to confirm each field. Removed nine temporary MySQL rows including the new service type link and price. Ordered data dumps matched across nine tables. Chrome returned to zero products and 108 service offerings with 105 warnings.

## Service duration edits

ClappN cfbe0a7 with pending BusinessServicesServiceImpl.update and BusinessServicesServiceImplTest changes. Maven offline compiler:testCompile surefire:test passed 25 tests across BusinessServicesServiceImplTest and BusinessServiceControllerTest. Verified a previously unset duration saved as 45 through JPA, committed, cleared and reloaded in isolated H2. Unit coverage includes zero and omission. Local backend reloaded via DevTools. Saved local Express login rejected before any fixture creation. No live API or browser edit verified.

## Catalog error indicators

Dashboard 4867f9c plus pending catalog changes, context root 7cdc543. npm run test passed 138 tests including src/common/components/CatalogIssueIcon.test.tsx covering store links, display names, pricing, dialog dismissal, corrections and packages. npm run lint, typecheck and build passed. Source inspection confirmed icon usage only on store product and service offerings (desktop and mobile) and packages. Chrome verification on local Express Saloons with Hitech City test records (root 7cdc543, backend cfbe0a7 and dashboard 4867f9c plus pending work). Matched incomplete product and service had no icon on business pages. Opened store price, minimum cost, MRP and package contents, price and display dialogs. Applied temporary catalog price corrections in MySQL and saved the inactive package in Chrome. Verified all three cleared after reload. Removed six rows, matched ordered dumps of nine tables, restored All accessible with 105 warnings on 108 service offerings.

## Express Saloons local import

Root 7cdc543 with pending context edits, ClappN cfbe0a7 with pending smoke/setup-express-saloons.ps1, dashboard 4867f9c with pending catalog work. Backed up affected tables via mysqldump. With local API offline, imported the script service list in one guarded MySQL transaction against local clapp. Joined stored offers to exact requested names, categories, business type and currency in a separate session. Both branches have 17 hair, 11 skin, 7 grooming, 11 waxing and 8 nail services in INR, with no prices or durations. Verified addresses, active business owner membership limited to this business, BCrypt match and zero packages. No API login or public catalog test.

## Mixed currency reports

2026-12-27. Root cb8cd2e, backend 2cc33e8 and dashboard 4773dcc plus pending customer-count source. Chrome at localhost:5173 signed in as the Kavya owner. Store `/store/1` Customers showed Ramu 4 orders ₹5,518.20 and Walkin Verify 4 orders ₹2,260.00, with Total Revenue ₹7,778.20. `/customers` first showed Total Orders 0 beside those spends. `CustomerManagementPage` now counts completed orders from the same `customerRevenue` buckets as spend. After that change Ramu showed Total Orders 4 and ₹5,518.20, Walkin Verify showed 4 and ₹2,260.00, and reload kept Ramu at 4. `/manage-lots?product=1` expanded Hair Rubber Bands lot `KAVYA-hair-rubber-bands` with sold 4 and Received ₹90.00. The sales dialog listed `4x25 (-10 discount)` ₹90.00. Product Details Lots for the same offering showed the same received amount and dialog. `/manage-lots?product=2` expanded Tic-Tac Hair Clips with sold 9 and Received ₹952.00. The dialog listed `4x210 (-42 discount)` ₹798.00, `3x35 (-5 discount)` ₹100.00 and `2x30 (-6 discount)` ₹54.00. `npx vitest run src/features/reports/sales.test.ts` passed 2 tests. `npx tsc --noEmit` and scoped ESLint on the changed files passed. Current Kavya sales are INR only. Temporary GBP fixtures from the earlier mixed-currency pass were not recreated.

Local V50, 2026-12-26. Chrome on Kavya with three temporary completed orders and linked invoices and lot allocations. POS today showed INR 25 (one) and GBP 80 (two, average 40). Home, Store Sales and Analytics showed INR 8193.20 / 682.77 average and GBP 80 / 40. Store Orders split revenue. Both invoice screens showed INR 6495 / 811.88 and GBP 80 / 40. Product 1 showed INR 125 and GBP 80. Customer spend split correctly but the count was zero, so the count now uses the same completed orders. That last change and expanded lot receipts lack Chrome confirmation after minimization. Standalone ReportsDashboard has no route. 132 dashboard tests, lint, typecheck, build and 96 targeted backend tests passed including same-price mixed lot sales. Removed fixtures and matched ordered data dumps for 14 tables. Original 11 completed sales INR 8168.20 restored.

## Mixed currency store metrics

Root 7cdc543, backend cfbe0a7 and dashboard 4867f9c with pending metrics changes. Added four tagged local completed orders directly to Kavya on V50, without POS or payment writes. INR 231.80 and GBP 20 today, GBP 60 two days ago and GBP 100 ten days ago. Chrome /store/1 matched independent SQL for daily INR 231.80 and GBP 20, seven-day INR 8400 and GBP 80, monthly INR 8400 and GBP 180, and monthly averages INR 700 (12 sales) and GBP 60 (3 sales). Transactionally removed exactly four test rows. SHA-256 matched the ordered 14-table before and after dumps. Chrome returned to 12 orders, 11 completed, INR 8168.20 monthly revenue and INR 742.56 average without GBP amounts.

## Store revenue by currency

Root 7cdc543, backend cfbe0a7 and dashboard 4867f9c plus pending edits. Offline Maven wrapper targeted tests passed (87) including StoreControllerTest with legacy INR and GBP. Dashboard npm run test passed (131) including RevenueAmounts.test.tsx. Typecheck, lint and build passed. Restarted the local backend. Chrome /store/1 monthly and last seven days revenue of INR 8168.20 and monthly average 742.56 matched a read-only SQL check on 11 completed sales. See the subsequent mixed currency store metrics check above.

## GBP cash sale

Local V50, root 7cdc543, backend cfbe0a7 and dashboard 4867f9c with pending currency changes. Chrome POS placed guest service order 13 for Dress Stitching in temporary store 50001. Recorded 700.00 cash against GBP 699.00 and completed the order. Kavya showed 12 INR orders. All accessible showed those plus the GBP order. Generated invoice 8 from Orders after the switch. Chrome PDF preview showed order 13, Currency GBP, Dress Stitching and total 699.00. Reopened /orders/13 in All accessible. Payment showed PAID £699.00. Thermal preview showed GBP, amount paid £699.00, received £700.00 and change £1.00. MySQL payment_info uses linked order currency, amount 699 and cash_received_minor 70000. No gateway involved. Closed previews without printing. Switched to Kavya and removed the eight temporary records transactionally. SHA-256 matched across ordered data dumps for 14 tables covering store, offerings, pricing, scope, stock, orders, payments and invoices. Audit events retained. One store, 12 INR orders and 7 INR invoices remain.

## Two-store currency switching

Root 7cdc543, backend cfbe0a7 and dashboard 4867f9c with pending V50 changes. Local Chrome on Kavya Retail Business switched between Kavya and temporary Test London GBP using WorkspaceSwitcher without a page reload. The same browser document showed INR to GBP and back on POS, Manage Products and Manage Services. Hair Rubber Bands was 25 with MRP 40 and Dress Stitching was 699 with MRP 899. The service average was 457.83. Orders and Invoices showed 12 and 7 INR rows on Kavya, zero in London, then all original INR rows on return. Removed the temporary store, two offerings, inventory, lot and two prices in a guarded transaction. SHA-256 matched for ordered before and after mysqldump data from store, store_offered_product, store_offered_service, store_inventory, product_lot, store_item_price, membership_store_scope, orders and invoice. Chrome returned to a single Kavya label. No new sales.

## Edit Store country picker

Root 7cdc543, backend cfbe0a7 and dashboard 4867f9c plus pending edits. StoreCountryField uses a native select with autocomplete off. Local V50 Chrome Edit Store on Kavya saved Austria (EUR) by mouse and Australia (AUD) by keyboard. Both persisted after reload and POS showed €25 and A$25 respectively. Initial comparison revealed creator replacement. StoreServiceImpl now preserves createdBy, covered by StoreServiceImplTest. After backend restart, repeated Australia by type-ahead and reloaded. UTF-8 comparison against a pre-test mysqldump showed only country_code and updated_at changed. Restored both and confirmed all fields matched and Chrome showed the INR default. Offline Maven targeted test run passed 87 tests. Dashboard npm run test passed 129 including StoreEditRoute.test.tsx. Typecheck, lint and build passed.

## Local V50 verification

Root 7cdc543, backend cfbe0a7 and dashboard 4867f9c with the pending store currency changes. Local clapp V49 mysqldump with routines, events and triggers contained 97 base tables matching information_schema and a completion marker. SHA-256 recorded locally during verification. The tested Java 21 build restarted on loopback port 9090 and Flyway applied V50. SQL confirmed success, one active unassigned store, all 12 orders and 7 invoices in INR.

Chrome on localhost:5173 showed the INR default and United Kingdom GBP search option in Edit Store. Chrome autofill intercepted the option click, so the save path was not tested live. A guarded MySQL update changed only Kavya country_code from NULL to GB. POS showed Hair Rubber Bands at £25 and Dress Stitching at £699. Services average changed from ₹457.83 to £457.83. All 12 orders and 7 invoices displayed INR. Restored NULL with a guarded update and confirmed INR returned before and after POS reload. No sale or payment submitted. Only one local store was available.

## Store currency

ClappN cfbe0a7 with pending changes, offline Maven wrapper test using Java 21 and a separate build directory. 87 targeted tests passed including StoreCurrencyTest, MeContextControllerTest and PaymentControllerIdorTest. The currency mismatch test verifies no gateway call. Dashboard 4867f9c plus pending changes passed npm run test (129 tests including src/common/useMoney.test.tsx and src/features/store/pages/StoreEditRoute.test.tsx), typecheck, lint and build. V50__store_country_and_currency.sql was not applied. Browser, provider and live MySQL checks remain open. Source diff checks passed. The backend generated app log has existing trailing whitespace.

## Brand-only edits without minimum cost

Root 7cdc543, local MySQL V49 and backend cfbe0a7 with existing service brand changes. Dashboard 4867f9c with pending catalog changes plus ServiceManagementPageNew, ServiceModal, serviceService and ServiceModal.test. In-app browser, Kavya Retail Business, Designer Blouse Stitching (1). Saved Apple and Samsung with blank minimum cost, reloaded, reopened Edit, cleared both, saved and reloaded. SQL confirmed brand IDs 1 and 2 then none. Minimum cost remained NULL at baseline and after each save. Price 799, MRP 999, duration 180, type 129 and categories 221 and 312 remained unchanged. The update date advanced to 2026-12-26. Restored the All business selection. Dashboard 127 tests in 42 files, typecheck, lint and build passed with the existing chunk-size warning. Tests cover omitted cost, explicit zero, new service, mixed edits and invalid replacement costs.

## Service brand persistence

Root 7cdc543, backend cfbe0a7 and dashboard 4867f9c with the V49 edits below. Local Chrome, Kavya Retail Business, Manage Services. Custom Stitching (5) started with zero brands. Saved Apple and Samsung, reloaded and reopened Edit, replaced Samsung with Sony, reloaded and reopened Edit, then removed both brands, saved and reloaded. The list and local MySQL agreed after each reload. The join table went from empty to IDs 1 and 2, then 1 and 3, then empty. All six services remained. Service fields matched the baseline except the updated date advanced from 2026-12-24 to 2026-12-26. Business type 129 and categories 221 and 316 were unchanged. Designer Blouse Stitching (1) was not saved because minimum cost is null and the form requires it.

## Local V49 catalog check

Root 7cdc543, backend cfbe0a7 and dashboard 4867f9c with the pending edits described below. MySQL 8.0.45 clapp was already at V48. The pre-V49 dump in the user profile CraftlineBackups folder included 96 table definitions, Flyway records and a completion marker. SHA-256 rechecked. No restore rehearsal. Started ServerApplication with the fresh catalog-verify49 classes and runtime dependencies on loopback port 9090. Flyway validated 49 migrations and applied V49 only. Both migration rows succeeded, all four V48 columns and both service-brand foreign keys were present. Health UP. Vite ran on localhost:5173 with VITE_API_BASE_URL set to http://localhost:9090 for this process. All three HTML routes returned 200.

Chrome, Kavya Retail Business / Kavya. Categories showed 31 parents and 230 children. Collapse all left 31, searching Bike Accessories returned one match under Automotive and clearing restored 31. Category writes disabled for this user. Products and Services each accepted Retail Store and Ladies Corner & Boutique, Electronics and Fashion, Apple and Samsung together in both filters and Add forms. Clearing restored 77 products and 6 services. Both forms were dismissed without saving. No live service brand persistence test. Service average price displayed a dollar sign and clipped at the tested width.

## Category navigation and service brands

Root 7cdc543 with shared context changes. Dashboard 4867f9c plus Categories hierarchy, navigation, tests and service brand forms, list, filters and request mapping. Backend cfbe0a7 plus businesstype service brand mapping, assignment tests and V49. Dashboard npm test passed 124 tests in 41 files, including collapsed category search, parent selection and multiple brand selections. Typecheck, lint and production build passed with the existing large chunk warning.

Maven default output has read-only generated resources. A temporary POM changed only the build directory to target/catalog-verify49. Offline JBR 21 with Byte Buddy agent passed 54 tests across BusinessProductServiceImplTest, BusinessServicesServiceImplTest, BusinessProductControllerTest, BusinessServiceControllerTest, BookingVisitServiceTest, CustomerAppServiceTest and FlywayMigrationHistoryTest. Verified V49 was copied. No migration was applied. Confirm MySQL persistence of two service brands and clearing them, plus browser layout on desktop and mobile, before rollout.

## Staff home visits

Root `3e9ddcf` with shared context updates. Backend `6d7ba63` on `dec26-dev` plus pending V47 `visit_location` on catalog and store services, HOME booking checks, and staff overlap by duration. Dashboard `32412e7` on `2026-08-09-8tt0` plus pending visit-location fields, Home Visits list and HOME booking form rules. Local backend on port 9090 applied V47 at 14:32 and restarted at 14:34. Dashboard Vite ran on port 5173.

Backend `.\mvnw.cmd -q "-Dtest=BookingVisitServiceTest,SubscriptionBookingServiceTest,FlywayMigrationHistoryTest,BookingCompletionInvoiceServiceTest" test` passed. Dashboard `npm run typecheck`, `npm run lint` and `DashboardShell.test.tsx` passed.

Local Chrome, signed in as the Kavya owner, opened `/manage-services`. Existing services showed Store. Alterations was edited to In store and home and then showed Store and home. `/store-offered-services` listed a Visit column; Alterations was still Store until the store offering was edited to In store and home, after which the row showed Store and home. `/home-visits` opened with 0 home visits. New Booking defaulted to At Home and listed only Alterations. Walkin Verify · 9000000001, Alterations, Praveena, 2027-01-08 16:00, address 12 Lake Road created booking #9. A second HOME booking for Ramu with Praveena at 16:15 showed `This employee is already booked in that time slot`. Booking #9 was confirmed and completed with Invoice #7. `/invoices` listed invoice 7 as Walkin Verify order 12 ₹150.00. Ramu then booked Flexible Package Alterations at home for 2027-01-09 11:00 as booking #10. Completing it reused Invoice #5. Active Subscriptions showed Flexible Package Alterations 1 left. `/bookings` New Booking for Ramu, Flexible Package, Dress Stitching, Praveena, 2027-01-10 10:00 STORE created booking #11. `/pos` still listed Alterations at ₹150.00 and Hair Care Combo at ₹210.00. Kavya Care Monthly #3 could not be booked on 2026-12-25 because its term starts 2027-01-25 and booking create checks that the subscription is active today.

## Subscription renewal, extra seats and booking quota errors

Root `3e9ddcf` with shared context updates. Dashboard `32412e7` on `2026-08-09-8tt0` plus pending booking API error text, remaining visits after reserved bookings, extra-seat names and renewal cash defaults. Local backend on port 9090. Dashboard Vite ran on port 5173.

Dashboard `npm run typecheck` and `npm run lint` passed.

Local Chrome, signed in as the Kavya owner, opened `/subscriptions` and Active Subscriptions. Flexible Package #2 showed buyer Walkin Verify and seats `#1 Walkin Verify`. Adding Ramu filled seat `#2 Ramu` and hid Add seat. `/bookings` New Booking for Ramu then listed both Flexible Package and Kavya Care Monthly. Kavya Care Monthly showed Alterations · 0 left disabled and Saree Pico · unlimited. A home visit on that subscription stayed on the form and showed `Phase 1 subscription visits are in-store only`. Submitting Alterations then showed `No remaining visits for this service`. Renew on Kavya Care Monthly #1 opened Sell with Kavya Care Monthly, 1 month ₹2000, buyer Ramu and cash 2000. After accepting terms and recording cash, Active Subscriptions showed Kavya Care Monthly #1 RENEWED and Kavya Care Monthly #3 ACTIVE 2027-01-25 to 2027-02-24 with Alterations 2 left and Saree Pico unlimited. `/invoices` listed invoice 6 as Ramu order 11 ₹2,000.00. The renewed row no longer offered Add seat.

## Booking multiple services

Root `3e9ddcf` with shared context updates. Backend `6d7ba63` on `dec26-dev` plus pending V46 `booking_service` rows, booking `serviceIds`, multi-service visit reservation and multi-line walk-in invoices. Dashboard `32412e7` on `2026-08-09-8tt0` plus pending New Booking service checkboxes. Local backend on port 9090 applied V46 at 08:34 and restarted at 08:35. Dashboard Vite ran on port 5173.

Backend `.\mvnw.cmd -q "-Dtest=BookingCompletionInvoiceServiceTest,BookingDetailsNameEnricherTest,SubscriptionBookingServiceTest,FlywayMigrationHistoryTest" test` passed. Dashboard `npm run typecheck` and `npm run lint` passed.

Local Chrome, signed in as the Kavya owner, opened `/bookings`. Existing rows still showed customer and service names after the V46 backfill. New Booking listed store services as checkboxes. Walkin Verify · 9000000001 with Alterations and Saree Pico, Praveena, 2027-01-03 11:00 created booking #7 as `Walkin Verify — Alterations, Saree Pico`. Confirm then Complete left booking #7 Completed with Invoice #4. `/invoices` listed invoice 4 as Walkin Verify order 9 ₹230.00. Flexible Package was then sold to Walkin Verify for cash ₹1800 as subscription #2. Active Subscriptions showed visits `2 unlimited, 6 3 left`. Booking #8 for Dress Stitching and Alterations, Praveena, 2027-01-04 12:00 STORE listed `Walkin Verify — Dress Stitching, Alterations`. Confirm then Complete left booking #8 Completed with Invoice #5. `/invoices` listed invoice 5 as Walkin Verify order 10 ₹1,800.00, the Flexible Package sale. Active Subscriptions then showed `2 unlimited, 6 2 left`. Pay-at-booking for a walk-in visit was not implemented. Walk-in cash is recorded when the booking is completed.

## Booking invoice after completion

Root `3e9ddcf` with shared context updates. Backend `6d7ba63` on `dec26-dev` plus pending V45 booking invoice link and completion invoice source. Dashboard `32412e7` on `2026-08-09-8tt0` plus pending completed-booking invoice display. Local backend on port 9090 applied V45 at 08:29. Dashboard Vite ran on port 5173.

Backend `.\mvnw.cmd -q "-Dtest=BookingCompletionInvoiceServiceTest,BookingDetailsNameEnricherTest,SubscriptionBookingServiceTest,FlywayMigrationHistoryTest" test` passed. Dashboard `npm run typecheck` and `npm run lint` passed.

Local Chrome, signed in as the Kavya owner, opened `/bookings`. Completed subscription booking #4 showed Invoice #2 and downloaded `invoice-2.pdf`. Booking #5 was confirmed then completed and showed Invoice #2. New Booking for Walkin Verify · 9000000001, Saree Pico, Praveena, 2027-01-02 10:00 created booking #6. Confirm then Complete left booking #6 Completed with Invoice #3 and downloaded `invoice-3.pdf`. `/invoices` listed invoice 2 as Ramu order 7 ₹2,000.00 and invoice 3 as Walkin Verify order 8 ₹80.00. `/pos` still listed Saree Pico at ₹80.00 and Hair Care Combo at ₹210.00. The cart stayed empty.

## Booking customer, service and staff names

Root `3e9ddcf` with shared context updates. Backend `6d7ba63` on `dec26-dev` plus pending booking name enrichment. Dashboard `32412e7` on `2026-08-09-8tt0` plus pending booking list name display. Local backend on port 9090. Dashboard Vite ran on port 5173.

Backend `.\mvnw.cmd -q "-Dtest=BookingDetailsNameEnricherTest,SubscriptionBookingServiceTest" test` passed. Dashboard `npm run typecheck` and `npm run lint` passed.

Local Chrome, signed in as the Kavya owner, opened `/bookings`. Rows showed Ramu — Alterations for bookings #1 to #3, Ramu — Saree Pico for bookings #4 and #5, and Praveena on booking #5. Expanding booking #5 showed Customer Ramu, Service Saree Pico and Staff Praveena. Searching `Praveena` left only booking #5. Thumbnails were not added.

## Booking form names and search

Root `3e9ddcf` with shared context updates. Dashboard `32412e7` on `2026-08-09-8tt0` plus pending booking form name, search and subscription service pickers. Dashboard Vite ran on port 5173. Local backend on port 9090.

Dashboard `npm run typecheck` and `npm run lint` passed.

Local Chrome, signed in as the Kavya owner, opened `/bookings` and New Booking. Store showed Kavya. Searching `Ramu` listed Ramu · 9985820070. Searching `9985820070` listed the same customer. After selecting Ramu, Subscription listed Kavya Care Monthly · 2026-12-25 to 2027-01-24. Service then listed Alterations · 0 left as disabled and Saree Pico · unlimited. Staff search `Praveena` left Praveena · 8333123456. Booking #5 was created for 2026-12-31 11:30 STORE Pending. Searching `Walkin Verify` showed no match and Create new customer. Saving Walkin Verify with phone 9000000001 selected that customer and listed store services because there was no active subscription. The form was cancelled without a second booking.

## Subscription package create options

Root `3e9ddcf` with shared context updates. Dashboard `32412e7` on `2026-08-09-8tt0` plus pending subscription package create options, package cards and direct sell pick. Dashboard Vite ran on port 5173. Local backend on port 9090.

Dashboard `npm run typecheck` and `npm run lint` passed.

Local Chrome, signed in as the Kavya owner, opened `/subscriptions`. New subscription package listed Monthly Care, Unlimited Care, Family Care and Flexible Package. Flexible Package opened with editable seats, services, quotas, terms and prices. Saving created Flexible Package with 2 seats, Dress Stitching unlimited, Alterations 3 visits, 1m ₹1800 and 3m ₹5000. The package list showed that card and Kavya Care Monthly, each with Sell this package. Sell this package on Flexible Package opened Sell Subscription with Flexible Package selected, term 1 month ₹1800 and cash received 1800. The sale was not recorded.

## Store subscription packages

Root `3e9ddcf` with shared context updates. Backend `6d7ba63` on `dec26-dev` plus pending V44 store subscription tables, `subscriptionmanagement` source, booking seat links, order item type 5, GST SAC lookup and subscription permission grants. Dashboard `32412e7` on `2026-08-09-8tt0` plus pending `/subscriptions` screens and optional booking `subscriptionSeatId`. Local backend on port 9090 applied V44 at 07:32. Dashboard Vite ran on port 5173.

Dashboard `npm run typecheck` and `npm run lint` passed. Backend `.\mvnw.cmd -q "-Dtest=SubscriptionBookingServiceTest,OrderCatalogPriceResolverTest,OrderServiceImplTest,RbacSeedDataConsistencyTest,FlywayMigrationHistoryTest" test` passed.

Local Chrome, signed in as the Kavya owner, opened `/subscriptions` from the sidebar. Subscription Packages listed Kavya Care Monthly with 2 seats, Alterations · 2 visits, Saree Pico · unlimited, and 1m ₹2000. Active Subscriptions showed subscription #1 ACTIVE 2026-12-25 to 2027-01-24, buyer 1, seat #1 customer 1, visits `6 2 left, 7 unlimited`. `/bookings` created booking #1 for customer 1, service 6, staff 1, seat 1 on 2026-12-26 11:00 STORE. Confirm then Complete left booking #1 Completed, and Active Subscriptions showed `6 1 left, 7 unlimited`. Booking #2 on 2026-12-27 12:00 was cancelled, and remaining stayed `6 1 left`. Booking #3 on 2026-12-28 13:00 was confirmed then marked No Show, and remaining became `6 0 left`. A later Alterations booking with seat 1 stayed on the form; the backend logged `No remaining visits for this service` and returned 400. Booking #4 for Saree Pico service 7 completed, and remaining stayed `6 0 left, 7 unlimited`. `/packages` still listed Hair Care Combo at package price ₹210.00. POS listed Hair Care Combo as Pkg ₹210.00, added it to the cart at ₹210.00, then the cart was cleared. Renewal and extra-seat assignment were not run in the browser. The booking form did not display the quota error text.

## Order and invoice package contents

Root `2030ff0` with shared context updates. Backend `789e843` on `dec26-dev` plus pending V43 package-content snapshots on order and invoice lines. Dashboard `8e2677b` on `2026-08-09-8tt0` plus pending order and invoice package-content display. Local backend on port 9090 applied V43 through DevTools at 21:03. Dashboard Vite ran on port 5173.

Dashboard `npm run typecheck` and `npm run lint` passed. `npx vitest run src/features/orders/components/OrderBreakdown.test.tsx src/features/pos/components/ThermalReceipt.test.tsx` passed. Backend `.\mvnw.cmd -q "-Dtest=PackageContentsJsonTest,InvoicePdfServiceTest,OrderServiceImplTest,OrderServiceImplIdorTest,FlywayMigrationHistoryTest" test` passed.

Local Chrome, signed in as the Kavya owner, placed cash order 6 for Hair Care Combo at ₹210.00, recorded ₹210 cash, and completed the order. Order details, the expanded Orders row and invoice 1 listed `2× Tic-Tac Hair Clips · Product` and `1× Alterations · Service`. Invoice PDF download returned `application/pdf`. Live PDF text extraction was not run because the PDF streams are compressed; `InvoicePdfServiceTest` extracted those same package lines from a generated PDF.

## POS package sales

Root `2030ff0` with shared context updates. Backend `789e843` on `dec26-dev` plus pending package checkout pricing, allocation and cashier `package.read`. Dashboard `8e2677b` on `2026-08-09-8tt0` plus pending POS package catalog and cart. Local backend on port 9090 restarted through DevTools at 20:56 and synced CASHIER to 15 permissions. Dashboard Vite ran on port 5173.

Dashboard `npm run typecheck` and `npm run lint` passed. `npx vitest run src/features/pos/pages/SaleRecovery.test.tsx src/features/pos/components/AdvancedPOSPaymentModal.test.tsx src/features/pos/hooks/useAdvancedPOS.test.tsx` passed. Backend `.\mvnw.cmd -q "-Dtest=OrderCatalogPriceResolverTest,OrderServiceImplTest,RbacSeedDataConsistencyTest" test` passed.

Local Chrome, signed in as the Kavya owner, opened `/pos`. Recent Items listed Hair Care Combo as Pkg ₹210.00, MRP ₹350.00, 40% off. Search found the same package with available quantity 9. Adding it put Hair Care Combo in the cart at ₹210.00. Proceed to Payment showed server preview payable ₹210.00. The cart was cleared. A cash package order was not placed.

## Package search multi-select

Root `2030ff0` with shared context updates. Dashboard `8e2677b` on `2026-08-09-8tt0` plus pending package search multi-select. Dashboard Vite ran on port 5173. Local backend on port 9090.

Dashboard `npm run typecheck` and `npm run lint` passed.

Local Chrome, signed in as the Kavya owner, opened `/packages` and New Package. The search box was empty and no catalog list was shown. Searching `hair` populated matching products with checkboxes. Hair Rubber Bands and Tic-Tac Hair Clips were selected and added together. Purchase total became ₹39.00. Searching `alter` listed Alterations as a service with Minimum cost ₹80.00. Adding that service raised purchase to ₹119.00 and checked Show as service. The draft was cancelled. Edit Package for Hair Care Combo showed the existing Tic-Tac and Alterations lines and hid the catalog until a search. That form was cancelled without saving.

## Package line purchase and min cost

Root `2030ff0` with shared context updates. Dashboard `8e2677b` on `2026-08-09-8tt0` plus pending package line cost display. Dashboard Vite ran on port 5173. Local backend on port 9090.

Dashboard `npm run typecheck` and `npm run lint` passed.

Local Chrome, signed in as the Kavya owner, opened `/packages` and Edit Package for Hair Care Combo. Search results showed product purchase cost. Tic-Tac Hair Clips showed Purchase ₹21.00, selling ₹30.00 and MRP ₹50.00. Alterations showed Minimum cost ₹80.00, selling ₹150.00 and MRP ₹250.00. Total purchase cost was ₹122.00.

## Store offered service add prices

Root `2030ff0` with shared context updates. Dashboard `8e2677b` on `2026-08-09-8tt0` plus pending store offered service add-dialog price fields. Dashboard Vite ran on port 5173. Local backend on port 9090.

Dashboard `npm run typecheck` and `npm run lint` passed.

Local Chrome, signed in as the Kavya owner, opened Store Offered Services and Add Service. The dialog showed Minimum cost, Selling price and MRP. Selecting Alterations prefilled 40, 150 and 250. Saving that already-offered service returned 400. Saree Pico was deleted and added again with minimum cost 30, selling 80 and MRP 120. The list showed Saree Pico at 80.00 / MRP 120.00. Change price then showed selling 80, minimum cost 30 and MRP 120.

## Service min cost and package catalog flags

Root `2030ff0` with shared context updates. Backend `789e843` on `dec26-dev` plus pending service minimum cost, package catalog flags and V42 source. Dashboard `8e2677b` on `2026-08-09-8tt0` plus pending service price fields, package search and catalog checkboxes. Local backend on port 9090 applied V42 through DevTools at 20:08. Dashboard Vite ran on port 5173.

Dashboard `npm run typecheck` and `npm run lint` passed. `npx vitest run src/features/packages/packagePricing.test.ts` passed. Backend `.\mvnw.cmd -q "-Dtest=PackagesOfferedByStoreServiceImplTest,StoreOfferedPackageControllerTest,StoreItemPriceServiceIdorTest,StoreServicePriceHandleServiceImplTest,ProductLotServiceImplTest" test` passed. Unauthenticated `GET /api/store-offered-packages/store/1` and `GET /api/business-service/list` returned 401.

Local Chrome, signed in as the Kavya owner, opened Manage Services. Add Service and Edit Service showed Minimum cost, Selling price and MRP. Alterations was saved with minimum cost ₹40.00, selling ₹150.00 and MRP ₹250.00. The list then showed Min 40.00. Store Offered Services Change price for Alterations showed selling ₹150, minimum cost ₹40 and MRP ₹250. `/packages` listed Hair Care Combo purchase ₹82.00 after the min-cost save. New Package searched Alterations and Tic-Tac Hair Clips by name. Adding 1× Alterations showed purchase ₹40.00 and checked Show as service. Adding 1× Tic-Tac Hair Clips raised purchase to ₹61.00 and checked Show as product. Unchecking Show as product and saving hid Hair Care Combo from Store Offered Products while Store Offered Services still listed it. Restoring Show as product returned the combo to Store Offered Products. Hair Care Combo remains purchase ₹82.00, package price ₹210.00 and expiry 2027-03-31.

## Package items, pricing and catalog

Root `2030ff0` with shared context updates. Backend `789e843` on `dec26-dev` plus pending package item, pricing and V41 source. Dashboard `8e2677b` on `2026-08-09-8tt0` plus pending package form and catalog sections. Local backend on port 9090 applied V41 through DevTools at 19:49 and restarted after the package item update fix at 19:54. Dashboard Vite ran on port 5173.

Dashboard `npm run typecheck` and `npm run lint` passed. `npx vitest run src/features/packages/packagePricing.test.ts` passed. Backend `.\mvnw.cmd -q "-Dtest=PackagesOfferedByStoreServiceImplTest,StoreOfferedPackageControllerTest,StoreItemPriceServiceIdorTest,StoreServicePriceHandleServiceImplTest,ProductLotServiceImplTest" test` passed. Unauthenticated `GET /api/store-offered-packages/store/1` returned 401.

Local Chrome, signed in as the Kavya owner, opened `http://localhost:5173/packages`. New Package searched Tic-Tac and Alterations by name and showed selling price, MRP and discount percent. Hair Care Combo used 2× Tic-Tac Hair Clips and 1× Alterations. The form suggested ₹210.00, total MRP ₹350.00, total selling ₹210.00 and discount ₹140.00 (40%). After save the list showed purchase ₹42.00, package price ₹210.00 and expiry 2027-03-31. Store Offered Products and Store Offered Services both listed Hair Care Combo. Changing Alterations selling price from ₹150 to ₹155 updated the package selling total and price to ₹215.00 and showed “Suggested package price is now 215.0”. Restoring Alterations to ₹150 returned the package to ₹210.00. Saving the reviewed package cleared the notice. A first update attempt failed on duplicate package items; the item merge fix was then verified by a successful save.

## Manage Lots grouped products

Root `a31160b` with shared context updates. Backend `849bb63` on `dec26-dev` plus pending store lot list. Dashboard `26dbd23` on `2026-08-09-8tt0` plus pending grouped Manage Lots. Local backend on port 9090 restarted through DevTools at 19:05. Dashboard Vite ran on port 5173.

Dashboard `npm run typecheck` and `npm run lint` passed. Backend `.\mvnw.cmd -q "-Dtest=ProductLotControllerTest,ProductLotServiceImplTest" test` passed. Unauthenticated `GET /api/product-lots?storeId=1` returned 401.

Local Chrome, signed in as the Kavya owner, opened `http://localhost:5173/manage-lots`. The product filter showed All products. The list showed 77 collapsed product groups and 77 lots. Clicking Tic-Tac Hair Clips expanded lot `KAVYA-tic-tac-hair-clips` with total 24, blocked 0, sold 5, remaining 19 and received ₹154.00. Clicking the product again collapsed the lot. Add Lot opened with a product selector. `/manage-lots?product=2` kept All products, filled the Kavya store filter, and expanded Tic-Tac Hair Clips.

## Manage Lots columns

Root `a31160b` with shared context updates. Dashboard `26dbd23` on `2026-08-09-8tt0` plus pending Manage Lots column changes. Dashboard Vite ran on port 5173. Local backend on port 9090.

Dashboard `npm run typecheck` and `npm run lint` passed.

Local Chrome, signed in as the Kavya owner, opened `http://localhost:5173/manage-lots`. Hair Rubber Bands lot `KAVYA-hair-rubber-bands` showed total 24, blocked 0, sold 4, remaining 20, received ₹90.00, MRP 40.00, selling price 25.00 and Active. Purchase cost opened ₹18.00 per unit, quantity 24 and entire lot price ₹432.00. The sales dialog listed `4x25 (-10 discount)` ₹90.00. Tic-Tac Hair Clips at `/manage-lots?product=2` showed total 24, blocked 0, sold 5, remaining 19, received ₹154.00, MRP 50.00 and selling price 35.00. The sales dialog listed `3x35 (-5 discount)` ₹100.00 and `2x30 (-6 discount)` ₹54.00. Product Details Lots for the same offering still showed the matching columns and received amount.

## Lot sales discount

Root `a31160b` with shared context updates. Backend `849bb63` on `dec26-dev` plus pending lot-sales source. Dashboard `26dbd23` on `2026-08-09-8tt0` plus pending lot sales display. Local backend on port 9090 restarted through DevTools at 18:27. Dashboard Vite ran on port 5173.

Dashboard `npm run typecheck` and `npm run lint` passed. Backend `.\mvnw.cmd -q "-Dtest=LotSalesQueryTest,ProductLotControllerTest" test` passed.

Local Chrome, signed in as the Kavya owner, opened Manage Lots for Tic-Tac Hair Clips. Lot `KAVYA-tic-tac-hair-clips` showed total 24, blocked 0, sold 5, remaining 19 and received ₹154.00. The sales dialog listed `3x35 (-5 discount)` ₹100.00 and `2x30 (-6 discount)` ₹54.00. The ₹5 is the line discount on the three ₹35 units. The ₹6 is the bill-discount share on one of the two ₹30 units from the mixed order.

## Store offered product and lot stock

Root `a31160b` with shared context updates. Backend `849bb63` on `dec26-dev` plus pending source. Dashboard `26dbd23` on `2026-08-09-8tt0` plus pending stock display changes. Dashboard Vite ran on port 5173.

Dashboard `npm run typecheck` and `npm run lint` passed. Vitest `lotStock.test.ts` passed 4 tests.

Local MySQL `clapp` store inventory and lots match. Hair Rubber Bands offering 1 has total 24, blocked 0, sold 4, remaining 20. Black Bead Chains offering 58 has total 24, blocked 0, sold 0, remaining 24. Local Chrome, signed in as the Kavya owner, showed Hair Rubber Bands at 24, 0, 4 and 20 on Manage Lots and Store Offered Products, and Tic-Tac Hair Clips at 24, 0, 5 and 19 on Manage Lots, Product Details and Store Offered Products. Store Offered Products also showed Black Bead Chains at remaining 24, total 24, blocked 0 and sold 0.

## Lot purchase cost and sales received

Root `a31160b` with shared context updates. Backend `849bb63` on `dec26-dev` plus pending GST, gateway, service-price and lot-sales source. Dashboard `26dbd23` on `2026-08-09-8tt0` plus pending GST, checkout, lot price and lot sales screens. Local backend on port 9090 restarted through DevTools at 17:23. Dashboard Vite ran on port 5173.

Dashboard `npm run typecheck` and `npm run lint` passed. Vitest `lotPurchaseMath.test.ts` passed 2 tests. Backend `.\mvnw.cmd -q "-Dtest=LotSalesQueryTest,ProductLotControllerTest" test` passed. Unauthenticated `GET /api/product-lots/1/sales` returned 401.

Local MySQL `clapp` has Hair Rubber Bands lot `KAVYA-hair-rubber-bands` quantity 24, purchase cost 18, sold 2. Completed order 1 allocated 2 units from that lot at selling price 25. Black Bead Chains lot `KAVYA-black-bead-chains` has sold 0. Browser sign-in as `admin@clapp.local` failed, so Manage Lots, Add Lot quantity/unit/total linking, the purchase-cost info dialog and the sales-history dialog were not exercised in Chrome.

## Lot MRP in price dialog

Root `a31160b` with shared context updates. Backend `849bb63` on `dec26-dev` plus pending GST, gateway and service-price source. Dashboard `26dbd23` on `2026-08-09-8tt0` plus pending GST, checkout and lot price dialog changes. Dashboard Vite ran on port 5173.

Dashboard `npm run typecheck` and `npm run lint` passed.

Local Chrome, signed in as Local System Admin on Kavya, opened Manage Lots for Black Bead Chains. Lot `KAVYA-black-bead-chains` showed Purchase cost 90, MRP 199 and Selling price 129.00. Edit Price opened Selling price 129 and MRP 199. Saving MRP 209 updated the row to MRP 209. MRP 199 was then restored. Product Details Lots for the same offering showed Purchase cost 90.00, MRP 199.00 and the Edit Price dialog with both fields.

## Lot, service price and history

Root `a31160b` with shared context updates. Backend `849bb63` on `dec26-dev` plus pending GST, gateway and `StoreItemPriceServiceImpl` service-price item-type source. Dashboard `26dbd23` on `2026-08-09-8tt0` plus pending GST, checkout and pricing screens. Local backend on port 9090 restarted through DevTools at 17:05:19. Dashboard Vite ran on port 5173.

Backend `.\mvnw.cmd -q "-Dtest=StoreServicePriceHandleServiceImplTest,StoreItemPriceControllerTest,StoreItemPriceServiceIdorTest" test` passed. Dashboard `npm run typecheck` and `npm run lint` passed. Vitest `PriceHistoryModal.test.ts` passed 1 test.

Local Chrome, signed in as Local System Admin on Kavya, opened Manage Lots for Hair Rubber Bands. The lot `KAVYA-hair-rubber-bands` showed purchase 18, MRP 40, selling 25.00, Edit Price and Price History. Edit Price saved 26.00, then restored 25.00. Product Details Lots showed MRP 40.00 and the same selling-price controls. Store Offered Products listed History for Hair Rubber Bands and showed ₹25.00 current, ₹26.00 historical and the earlier ₹25.00. Store Offered Services listed Change price and History. Alterations saved selling ₹155.00 and MRP ₹255.00, history showed ₹155.00 current and ₹150.00 historical, then the original ₹150.00 / MRP ₹250.00 were restored. MRP history is not stored; history lists selling prices only.

## Cash and gateway checkout

Root `a31160b` with shared context updates. Backend `849bb63` on `dec26-dev` plus pending GST and payment source. Dashboard `26dbd23` on `2026-08-09-8tt0` plus pending GST and checkout screens. Local backend on port 9090 restarted at 16:40:38; `/actuator/health` reported UP. Payment startup listed Stripe and Razorpay with relaxed non-prod checks.

Backend `.\mvnw.cmd -q "-Dtest=OrderServiceImplTest,PaymentServiceImplTest,PaymentControllerIdorTest" test` passed 60 tests. Coverage includes unpaid gateway completion denial, paid gateway completion, Razorpay signature rejection, captured Razorpay settlement, unpaid Stripe session rejection, paid Stripe session settlement, and cash-order gateway initiation denial. Dashboard `npm run typecheck`, `npm run lint` and Vitest for `cashReceipt`, `AdvancedPOSPaymentModal` and `SaleRecovery` passed 20 tests.

Local Chrome, signed in on Kavya, showed Cash, Razorpay and Stripe on checkout. Cash kept Place cash order. Razorpay placed order 2 for ₹80.00 as BLOCKED PENDING. Pay with Razorpay returned `Razorpay keys not configured. Set RAZORPAY_KEY_ID and RAZORPAY_KEY_SECRET.` Orders showed Collect payment. Resume reopened Pay with Razorpay. `/payment/callback?orderId=2&status=cancelled` reported that payment was cancelled and the order is still pending. A captured Razorpay or Stripe payment was not exercised. Order 2 remains pending. Platform `collects_consideration` was left unchanged.

## GST compliance flow

Root `a31160b` with shared context updates. Backend `849bb63` on `dec26-dev` plus pending V40 and GST source. Dashboard `26dbd23` on `2026-08-09-8tt0` plus pending GST screens. Local backend on port 9090 applied V40; `/actuator/health` reported UP. Startup synced `BUSINESS_OWNER` to 82 permissions. Unauthenticated `GET /api/gst/platform` returned 401.

Backend `.\mvnw.cmd -q "-Dtest=GstRulesTest,OrderServiceImplTest,PromotionControllerManualPermissionTest,InvoiceServiceImplUnitTest,InvoicePdfServiceTest,RbacSeedDataConsistencyTest,FlywayMigrationHistoryTest" test` passed 66 tests. `GstRulesTest` covers composition and unregistered GST suppression, intra-state CGST/SGST versus IGST, TCS on taxable value excluding GST, seller-collected cash, exempt supplies, and GSTIN/HSN validation. Dashboard `npm run typecheck` and `npm run lint` passed.

Local Chrome opened the dashboard sign-in page. Sign-in as `admin@clapp.local` failed, so `/gst-settings`, the Kavya business GST tab, product HSN fields, checkout preview and invoice PDF were not exercised. Kavya state code, GSTIN, HSN/SAC and GST rates were not written. GSTR-8 filing, TCS return adjustments and section 9(5) services were not implemented.

## Cash-first role grant alignment

Root `4165019` with shared context updates. Backend `a8b169c` on `dec26-dev` plus pending audit source, V39 and RBAC seed edits. Dashboard `ec59f46` on `2026-08-09-8tt0` plus pending role, route and store-assignment files. Local backend on port 9090 realigned grants on startup; `/actuator/health` reported UP. Dashboard Vite ran on port 5173.

Backend `.\mvnw.cmd -q "-Dtest=RbacSeedDataConsistencyTest,RolePermissionMatrixAspectTest,EmployeeServiceTest" test` passed 221 tests. Consistency checks cover cashier POS reads, missing refund and invoice-create grants, store-manager create grants, owner coupon grants, `STORE_ADMIN`, and owner delegation of the cash-first staff roles. Employee assignment now rejects an empty store list for `STORE_ADMIN`. Dashboard `npm run typecheck`, `npm run lint` and `npm test` passed. Vitest ran 110 tests in 34 files.

Startup synced business owner 80, business admin 54, business manager 30, store owner 60, store admin 54, store manager 59, cashier 14, sales associate 14, inventory manager 21 and HR 0. Live `/api/me/context` matched those requested-role counts. Cashier `GET /api/store-service` and `GET /api/store-inventory/454` returned 200. Cashier refund and invoice generate returned 403. Store manager refund returned 403. Owner promotions returned 200. Store owner promotions returned 403. Business manager invoice generate returned 200 for completed order 40. Probe output is in `ClappN/target/rbac-grant-apply-verify.json`.

Local Chrome signed in cashier, business owner and store manager. Cashier POS listed Thorough Template Product and Thorough Template Service, and Promotions showed Access Denied. Owner opened Promotions with New available. Store manager opened Manage Products with Add Product enabled and Delete disabled. `thorough.store_admin@clapp.test` still returned 401 because that fixture account was not created. Isolated MySQL and a live owner assignment of `STORE_ADMIN` were not exercised.

## Permission catalog and role scope review

Local MySQL `clapp` after backend RBAC alignment. 206 permissions, 36 roles. Live `role_permission` rows match `RbacSeedData`. `STORE_ADMIN` is absent. Twenty roles have no grants after alignment, including `GUEST` and the SQL-only specialist roles. Leftover live role `HR` keeps `user.create`, `user.read`, `user.update`, `user.delete` and `user.permissions`.

Requested grant counts: business owner 75, business admin 50, store owner 93, store manager 60, cashier 15, business manager 28. Cashier is missing `store_service.read` and `inventory.read` for POS. Business manager lacks `payment.create` and `invoice.create`. Business admin lacks `inventory.create` and `pricing.create`. Store manager lacks `pricing.create` and `product.create`. Business owner lacks coupon permissions, so Promotions stays denied. Store owner holds `store.delete`, catalog delete and coupon writes that the business owner does not have. Cashier still holds `payment.refund` and `invoice.create`. Probe output is in `ClappN/target/rbac-live-catalog.json`. No seed grants were changed in this pass.

## Durable mutation audit

Root `4165019` with shared context updates. Backend `a8b169c` on `dec26-dev` plus pending audit source and V39. Dashboard `ec59f46` on `2026-08-09-8tt0`, unchanged. Local backend on port 9090 applied V39; `/actuator/health` reported UP.

Backend `.\mvnw.cmd -q "-Dtest=AuditEventServiceTest,AuditCaptureFilterTest,UserScopeFilterTest,AuthControllerTest,AuthenticationSessionServiceTest,RequirePermissionInterceptorTest,RequirePermissionAspectTest,OrderServiceImplTest,ProductLotServiceImplTest" test` passed 106 tests. `AuditEventServiceTest` covers actor and workspace persistence, failed-login identity lookup and business-plus-member listing. `AuditCaptureFilterTest` covers successful customer create, skipped login, denied GET and skipped successful GET.

Live Thorough Test Business API checks used the existing thorough accounts. Failed cashier login returned 401. Owner customer create returned 201 for customer 18. Cashier product create, employee history, order cancel and audit list returned 403. Cashier foreign business 302 and unassigned store 53 returned 403. Store owner updated lot 34 price and kept 120. Cashier placed order 40 for ₹120, recorded cash and completed it. Store owner generated invoice 8. Lot 34 BLOCK, UNBLOCK and SOLD for order 40 stored `performedBy` 214. Owner `GET /api/audit-events?limit=80` returned AUTH_LOGIN success and failure, AUTH_LOGOUT, customer create, lot price update, order create, cash receipt, completion, invoice generate, PERMISSION_DENIED, ACCESS_DENIED and SCOPE_DENIED, with actor, business and store where those values apply. Cashier audit list returned 403 `user.read`. Probe output is in `ClappN/target/audit-live-verify.json`.

Request bodies, passwords and payment secrets are not stored. Login, refresh and validate are recorded only through the explicit auth events. Isolated MySQL upgrade from a populated pre-V39 snapshot, dashboard audit UI, refund of a captured payment, password-reset live flow and STORE_ADMIN were not exercised.

## Role permission and audit validation

Local Java on port 9090, dashboard on port 5173, and the Thorough Test Business fixture on local MySQL `clapp`. Backend `a8b169c` on `dec26-dev`. Dashboard `ec59f46` on `2026-08-09-8tt0`. No application source changes. Probe scripts and JSON results are in `ClappN/target/role-*-audit.*`.

Requested roles: BUSINESS_OWNER, BUSINESS_ADMIN, STORE_OWNER, STORE_ADMIN, STORE_MANAGER, CASHIER, BUSINESS_MANAGER. `STORE_ADMIN` is absent from `RbacSeedData`, `db/role-permissions-data.sql` and dashboard routes. Login as `thorough.store_admin@clapp.test` returned 401.

Live `/api/me/context` permission counts: owner 75, admin 50, store owner 93, store manager 60, cashier 15, business manager 28. Store scopes: owner, admin and business-wide manager saw stores 53, 353 and 454. Store owner and store manager saw 53 and 454. Cashier saw 454 only. Foreign business 302 and unassigned stores returned 403.

API activities: all six existing roles created a customer. Store manager created lot 34. Store owner set lot price 120. Store manager and business admin were denied `pricing.create`. Cashier placed order 38 for ₹120, was denied cancel (`order.update`), recorded cash and completed the order. Invoice 6 generated for roles with `invoice.create`. Business manager was denied invoice create. Refund authz: owner, admin and business manager 403; store owner, store manager and cashier passed authz and received 400 for a missing payment. Business owner assigned the business manager to stores 53 and 454, then restored business-wide access. History recorded those assignment changes with `changedByUserId` 206. Cashier history read returned 403 `user.read`.

Dashboard Chrome signed in each existing role. Owner opened POS, Orders and Customers, and Promotions showed Access Denied. Admin opened Manage Products with Delete disabled and was denied User Role Permissions. Store owner opened User Role Permissions and was denied Business. Store manager opened Manage Products with Add Product disabled. Cashier opened POS, added the ₹120 product, saw completed order 38, and was denied Lots and Invoices. Business manager saw all three stores, opened Employee Management with writes disabled, and was denied Lots, Invoices and Business.

Audit: `ClappN/logs/app.log` recorded failed login WARN, permission deny WARN and scope deny WARN. Successful login was not logged as a login event; later requests logged `Loaded user`. Permission grants were DEBUG under the dev profile. Customer create, lot price, cash receipt, order complete and invoice generate had no durable audit row. Membership history is the durable record for the manager assignment. Lot 34 transactions recorded BLOCK, UNBLOCK and SOLD for order 38, with `performedBy` 0. Production `logging.level.biz.craftline.server=INFO` would hide DEBUG grants.

Isolated MySQL, a real refund of a captured payment, and every dashboard write control were not exercised. That pass recorded the missing durable mutation audit; the later implementation is in [Durable mutation audit](#durable-mutation-audit).

## Catalog and lot MRP

Root `0c77ba9` with shared context updates. Backend `b21972d` on `dec26-dev` plus pending MRP source and V38. Dashboard `0b196a7` on `2026-08-09-8tt0` plus pending catalog, lot, offering and POS display files. Local backend on port 9090 applied V38; `/actuator/health` reported UP.

Backend `.\mvnw.cmd -q "-Dtest=CatalogMrpTest,BusinessProductServiceImplTest,BusinessServicesServiceImplTest,FlywayMigrationHistoryTest" test` passed 25 tests. `CatalogMrpTest` covers missing MRP, selling at or below MRP, negative MRP and selling above MRP. The existing catalog service tests do not assert MRP persistence. Dashboard `npm run typecheck`, `npm run lint`, `npm test` and `npm run build` passed. Vitest ran 110 tests in 34 files, including `mrpDiscount.test.ts`. The production build reported a chunk-size warning. Bundle `dist/assets/index-f8189abd.js`.

Local Chrome used the signed-in Kavya Traders business-owner session.

- Manage Products saved `MultiSelect Verify Product` with catalog price 80 and MRP 100. The list showed `80.00` and `MRP 100.00 20% off`.
- Manage Services saved `MultiSelect Verify Service` with price 100 and MRP 125. The edit form showed `20% off`. The list showed `100.00` and `MRP 125.00 20% off`.
- Manage Lots saved MRP 120 on Bangles FEFO lot `sdgrtgrtb`. The lot list showed purchase cost `$100` and `MRP $120`.
- Store Offered Products showed Bangles at `90.00` with `MRP 120.00 25% off`. Product Details showed the same selling price, MRP and discount. POS featured and recent Bangles cards showed `₹90.00` and `MRP ₹120.00 25% off`.

Kavya Ladies Corner & Boutique had no store-offered services, so POS and offering service MRP display were not live-checked. `MultiSelect Verify Product` and `MultiSelect Verify Service` remain inactive. Isolated MySQL upgrade from a populated pre-V38 snapshot was not run. Checkout math was not re-run; MRP is display-only against the current selling price.

## Sidebar permission visibility

Root `0c77ba9` with shared context updates. Backend `b21972d` on `dec26-dev`, unchanged. Dashboard `0b196a7` on `2026-08-09-8tt0` plus pending catalog files and `DashboardShell.test.tsx`.

`getLinks` already hides a destination unless `canOpenRoute` allows it. Dashboard `npm run typecheck` and `npm run lint` passed. `DashboardShell.test.tsx` passed, including a BUSINESS_OWNER fixture that keeps only Products when the account has `product.read`, and a broader owner fixture that omits Business Types, Access Privileges and Promotions.

Local Chrome used the signed-in Kavya Traders business-owner session. Profile showed BUSINESS_OWNER and 75 permissions. The sidebar listed Dashboard, Business, Stores, Categories, Products, Services, Store Offered Products, Store Offered Services, Packages, Point of Sale, Orders, Customers, Bookings, Lots, Invoices, User Management, Employee Management, User Role Permissions and Profile. Business Types, Access Privileges and Promotions were absent. Direct visits to `/promotions`, `/privileges` and `/business-types` showed Access Denied. Packages opened from the sidebar. A live cashier or other restricted role was not signed in for this pass.

## Assigned-store business type defaults

Root `0c77ba9` with shared context updates. Backend `b21972d` on `dec26-dev`, unchanged by this slice. Dashboard `0b196a7` on `2026-08-09-8tt0` plus pending catalog multi-select files and the assigned-store default files. Local backend `/actuator/health` reported UP.

Dashboard `npm run typecheck`, `npm run lint`, `npm test` and `npm run build` passed. Vitest ran 106 tests in 33 files, including `assignedStoreBusinessTypes.test.ts`. The production build reported a chunk-size warning. Bundle `dist/assets/index-b263767b.js`.

Local Chrome used the signed-in Kavya Traders business-owner session. Stores listed one assigned store, Kavya Ladies Corner & Boutique. Edit Store showed Retail Store. No save was performed.

- Reloading `/manage-products` preselected Retail Store. Add Product opened with Retail Store. Edit on `MultiSelect Verify Product` still showed Retail Store and E-Commerce Platform. Clear all filters restored All Business Types and the same 7 products.
- Reloading `/manage-services` preselected Retail Store. Add Service opened with Retail Store. Edit on `MultiSelect Verify Service` still showed Retail Store and E-Commerce Platform. Clear all filters restored All Business Types and the same 4 services.

The helper tests cover collecting every unique type from assigned stores, keeping only the active business, and returning no defaults when no assigned store matches. A live session whose assigned stores use more than one business type was not available. SYSTEM_ADMIN with no active business is coded to skip defaults; that path was not exercised in Chrome.

## Catalog multi-select

Root `0c77ba9` with shared context updates. Backend `0e499fd` on `dec26-dev` plus pending catalog changes and V37. Dashboard `0b196a7` on `2026-08-09-8tt0` plus pending catalog form, filter and client changes. Local backend on port 9090 applied V37; `/actuator/health` reported UP.

Backend `.\mvnw.cmd -q "-Dtest=BusinessProductServiceImplTest,BusinessServicesServiceImplTest,BusinessProductControllerTest,BusinessServiceControllerTest,FlywayMigrationHistoryTest" test` passed 46 tests. Those service and controller tests still cover single assignment. They do not assert join-table persistence of extra IDs. Dashboard `npm run typecheck`, `npm run lint`, `npm test` and `npm run build` passed. Vitest ran 103 tests in 32 files, including `catalogFilterMatch.test.ts`. The production build reported a chunk-size warning.

Local Chrome used the signed-in Kavya Traders business-owner session.

- Manage Products filters accept multiple business types, categories and brands. Fashion plus Beauty & Personal Care showed Bangles. Adding Apple hid Bangles. Adding Lifestyle restored Bangles. Retail Store plus E-Commerce Platform kept Bangles.
- Add Product saved `MultiSelect Verify Product` with Retail Store and E-Commerce Platform, Electronics and Fashion, and Apple and Samsung. The list showed the joined names. Edit reloaded all six chips. Filtering by E-Commerce Platform showed only that product. Delete was unavailable, so the product was deactivated. Totals after that run: 7 products, 5 active, 2 inactive.
- Manage Services filters accept multiple business types and categories. Food hid Thorough Template Service; adding Thorough Category restored the original three services.
- Add Service saved `MultiSelect Verify Service` with Retail Store and E-Commerce Platform and Electronics and Fashion. The list showed Electronics, Fashion. Edit reloaded both business-type chips and both category chips. Filtering by E-Commerce Platform showed only that service. Adding Fashion, then Electronics, kept it visible. Delete was unavailable, so the service was deactivated. Totals after that run: 4 services, 3 active, 1 inactive.

Existing single-ID create and update clients remain compatible. Isolated MySQL upgrade from a populated pre-V37 snapshot was not run in this pass.

## Store edit route

Root a6dffeb with context updates, dashboard 03bb303 with MasterPage, routePermissions, StoreHeader, useStore, StoreListPage and StoreEditRoute.test changes. MemoryRouter with mocked store hooks verified /stores/edit/953 selects the requested record, preserves inactive status on update and returns to /stores. Missing records and read-only users cannot open the editor. Dashboard tests passed 100/100 across 31 files. Typecheck, lint and build passed. Local Chrome subsequently showed the Edit Store dialog at /stores/edit/953. Name, owner, description, address, phone, email, hours and active status matched /store/953. The form showed Retail Store. No save performed. The separate button navigation check was interrupted by user activity.

## POS session recovery

2026-12-27. Root cb8cd2e, backend 2cc33e8 and dashboard 4773dcc plus pending POS recovery source. Chrome at localhost:5173 signed in as the Kavya owner. Temporary store `POS Recovery Verify` (53) was created under Kavya Retail Business. POS on Kavya added one Hair Rubber Bands at ₹25.00. Switching to store 53 showed an empty cart and no catalog. Switching back restored Hair Rubber Bands and ₹25.00. Proceed to Payment, customer name Recovery Buyer, phone 9000000099 and notes `Keep this note` survived the same switch. Continue as guest then Place cash order created order 56 BLOCKED PENDING ₹25.00. Cash received 30 was entered and not recorded. Store 53 again showed an empty cart. Returning to Kavya resumed order 56 Awaiting cash with Cash received blank. Orders cancelled 56 and released stock. Owner Delete stayed disabled, so store 53 was deactivated. Reload hid store 53 and left Kavya selected. Isolated SQL deactivation of a second live store was not repeated. Order 56 remains cancelled. Store 53 remains inactive.

Root 515c1fc with shared context edits. Dashboard 8a6fb5a plus existing auth and switcher edits and new AuthProvider, saleSession, POSPage_refactored, useAdvancedPOS, StoreSalesGate, POSCheckoutCustomer and AdvancedPOSPaymentModal changes. Backend 92b9394 with existing context and log edits, unchanged by this fix.

Dashboard npm test passed 97 tests in 30 files. SaleRecovery.test.tsx uses the real gate, POS page, cart and checkout with mocked APIs and catalog selection. Two store checkouts restored distinct notes, customer inputs and coupon. Another user did not see the cart. Clearing removed details. A store pause and a store switch both cleared cash. A paid order was rejected. Switching during placement waited for the result and accepted a new cash amount once. Typecheck, lint and build passed. Build reported a chunk size warning.

Automatic recovery lives in the signed-in tab until reload, logout or an incompatible permission change. Previously saved unscoped local drafts remain untouched and are not assigned to any user. The 2026-12-27 Chrome store-switch retest is recorded above.

## POS store switch after deactivation

Root 515c1fc with context edits, backend 92b9394 and dashboard 8a6fb5a with the same pending workspace changes as below. In-app browser and isolated MySQL V36, one manager login. For each case deactivated Beta Two (22) in SQL, clicked Switch to Beta Three (23), reactivated 22, confirmed 23 remained selected and manually selected 22. No reload or sign-in between cases.

- Two Canvas Totes at ₹250 total and a separate three-item ₹375 checkout with an unsaved buyer name each returned to an empty cart and zero drafts. No save prompt appeared. Neither created an order or reservation. The next checkout had a blank name.
- Guest order 2 for ₹125 with ₹200 entered but unrecorded returned to an empty cart. Beta Three had no orders or sale details. Beta Two Orders showed order 2 pending. Record cash reopened it with a blank amount. Re-entering ₹200 and recording once showed ₹75 change.
- SQL showed only the prior paid order 1 and new paid order 2 at store 22. Payment 2 held ₹125 and 20000 minor units received. Two total item rows and two allocations. Available stock moved from 98 to 97 and reserved stock from two to three at placement, unchanged after recovery. Restored all store statuses and signed out. No application changes.

## POS sale interruption and recovery

Root 515c1fc with pending context, backend 92b9394 and dashboard 8a6fb5a with existing workspace changes. Chrome on isolated MySQL V36 used one signed-in Store Manager tab at Beta Two. Toggled synthetic store 22 directly in MySQL three times from active to inactive and back. No page reload, business change or alternative store selection. StoreSalesGate checks on focus and visibility and polls every ten seconds while visible.

1. Cart with two Canvas Totes at ₹125 each disappeared behind the inactive notice. On reactivation the same two items and ₹250 payable returned.
2. Unsaved checkout also disappeared. Demo Buyer, quantity and quote returned intact. Neither cycle created orders, payments or reservations. Cleared the test name to proceed as a guest.
3. Placed order 1 and entered ₹300. During deactivation Record cash disappeared. A separate authenticated POST /api/orders/1/cash-receipt with amountReceivedMinor 30000 returned HTTP 400 for inactive store. MySQL retained one BLOCKED order, one PENDING payment with no tender and two reserved units. After reactivation and returning focus, ₹300 and ₹50 change were intact. One Record cash action produced one PAID payment for ₹250 with tender 30000 minor units. Done returned to an empty cart. MySQL confirmed one order, one item row, one lot allocation and two units still reserved pending fulfillment. Store statuses restored. No live business data or payment gateway used.

## Signed-in store status changes

Root 515c1fc, backend 92b9394 and dashboard 8a6fb5a with the pending workspace switcher and query test changes below. Chrome used one synthetic employee login against isolated V36. Changed store.status directly in the fixture while the dashboard overview stayed open. No reload or second login.

- Alpha cashier with one active store and an inactive duplicate saw Alpha One → No active stores → Alpha One as plain text.
- Beta manager selected Beta Two. Deactivation replaced the dropdown with Switch to Beta Three. Without user action, reactivation restored the dropdown with Beta Two selected.
- Repeated deactivation and explicitly switched to Beta Three. Its name appeared directly. Reactivating Beta Two restored the dropdown with Beta Three still selected.

Confirmed all five fixture store statuses matched baseline. Signed out of the isolated tab. No changes to Kavya Traders. This verifies the switcher, not administrative edit controls or transaction writes.

## Workspace query regression

Backend 92b9394 plus pending workspace controller and DTO, new MeContextControllerTest and existing log changes. Root 515c1fc with context edits. Dashboard 8a6fb5a with existing switcher edits unchanged. Java 17 offline Maven `mvn -o -Dtest=MeContextControllerTest,UserScopeResolverTest,SecurityContextServiceScopeTest,OperationalAccessTest test` passed 30 tests without skips. Five controller tests use H2 with constructed request scopes and real SQL for business names, active siblings, inactive duplicates, unassigned and foreign stores, missing store.read, empty selection and unrestricted scope. This complements the live MySQL evidence below.

## Local workspace header verification

Chrome on localhost:5173/home with the local API on 9090 and existing business owner session showed Kavya Traders and Kavya Ladies Corner & Boutique as plain text with no dropdown. Stores count was one. Read-only local MySQL confirmed active 953 and inactive 954 under 1052. Focused WorkspaceSwitcher and AuthProvider Vitest rerun passed all six tests. Local verification used the workspace switcher revisions below with migration and demo seeding disabled.

## Workspace switcher

Root 515c1fc with pending context edits. Backend 92b9394 with MeContextController and MeContextResponse changes and pre-existing log edits. Dashboard 8a6fb5a with AuthProvider, WorkspaceSwitcher, their tests and meContextService changes. Java 17 offline Maven test passed 73 cases across FlywayMigrationHistoryTest, UserScopeResolverTest, SecurityContextServiceScopeTest, EmployeeServiceTest, MembershipServiceTest and OperationalAccessTest. Dashboard npm test passed 94 tests across 29 files. npm run typecheck and npm run build passed with a Vite chunk size warning.

In-app browser on isolated V36 verified named businesses, Alpha's single active store as text despite an inactive duplicate, Beta's two assigned active options excluding an unassigned third, selection of Beta Three, return to Alpha and reload. Signed out and shut down the fixture. Component tests cover the single-business example, empty choices and explicit switching away from an inactive store. AuthProvider.test.tsx verifies the sole store is resolved and persisted with its business.

## V35 grant preflight

Root 515c1fc with pending documentation, backend 92b9394 with existing log changes, dashboard 8a6fb5a untouched. Ran V35_GRANT_PREFLIGHT.sql via mysql on isolated MySQL 8.0.45 after Flyway target 35. Empty input returned READY with zero totals. Five synthetic accounts with six memberships included a suspended business, overlapping denials and extra account and membership role grants. Two users had five ambiguous grants. One distinct grant needed review across two active businesses. Other rows comprised four KEEP_DENIED, three ROLE_COVERED and one HOLD_INACTIVE. Flyway target 36 applied one migration and validated. PowerShell Compare-Object matched all ten predicted grant ID, membership ID and denial flag combinations against archived grants without a membership copy. Running the preflight on V36 returned STOP_CHECK_FLYWAY. No production data tested.

## Archived grant review

Root 515c1fc with existing context edits, backend 92b9394 with pre-existing log changes, dashboard 8a6fb5a clean. Ran V36_GRANT_REVIEW.sql through the MySQL client in read-only transactions on local development and isolated upgrade-13072 with super_read_only enabled on the fixture. Confirmed version 36 on both. [Counts and decisions](V36_GRANT_REVIEW.md) exclude production. Fixture shutdown confirmed.

## Populated V35 upgrade

Backend 92b9394 with an existing dirty application log, root 515c1fc with context edits, dashboard 8a6fb5a untouched. Isolated MySQL 8.0.45, db/bootstrap/mysql8-core-schema.sql, Flyway 9.16.3 baseline 1 and target 35. Loaded synthetic data before starting ServerApplication with seeding and automatic baselining disabled. Startup applied only V36__membership_permission_overrides.sql. Flyway validate and a second migrate passed with zero pending migrations. No separate V35 application revision was available. The baseline was SQL data, not a pre-upgrade API run.

Five accounts each had inventory.read and booking.read grants plus user.read and booking.read denials. A minimal fixture role granted user.read and order.read. Immediate comparison matched all 20 legacy rows including IDs, reasons, actors and timestamps, nine table checksums and 35 prior migration history entries. V36 archived 16 member overrides and left four nonmember overrides active. Four grant pairs and 12 denial pairs appeared on the expected memberships.

| Case | Memberships | Effective V36 behavior |
| --- | --- | --- |
| 1 | Alpha | Inventory allowed only in Alpha |
| 2 | Alpha and Beta | Inventory blocked in both until an explicit Alpha grant enabled Alpha alone |
| 3 | Alpha and suspended Beta | Inventory blocked in both before and after Beta reactivation |
| 4 | Suspended Beta only | Grant copied, usable in Beta only after reactivation |
| 5 | None | Account retained inventory.read but neither tenant was accessible |

PowerShell Invoke-WebRequest checked /api/me/context and inventory, employee, booking and order reads with Alpha, Beta and neither header. All 24 contexts and 96 reads matched, including denials overriding role permissions and overlapping grants. No-header reads targeted Alpha. Both active memberships required selection. Local evidence in ClappN/target/upgrade-13072/initial.csv and reactivated.csv. Restored suspended statuses and removed the test reassignment. Only the membership checksum changed after the lifecycle tests, consistent with the two updated timestamps. Services stopped. Production data was not used.

## Dual membership writes

Codex reused the isolated MySQL V36 fixture below. Backend 92b9394, dashboard 8a6fb5a untouched, root 515c1fc with pending context changes. Started ServerApplication with seeding disabled. PowerShell Invoke-WebRequest used one login per role assignment. The same employee was Store Manager in Alpha and Cashier in Beta, then the reverse. Separate synthetic employee targets, bookings and stock rows existed in both businesses.

For each target, tried PUT /api/employees/{membershipId}, POST /api/booking-details/{id}/status, POST /api/store-inventory/{storeId}/{productId}/add and /sell, and POST /api/customers with matching and mismatched business and store fields. Local evidence is in ClappN/target/write-regression.csv. Suffix 1 denotes Alpha and 2 denotes Beta. For mixed customer bodies, target denotes the business and the store belongs to the other business.

| Request headers | HTTP 200 or 201 | HTTP 403 |
| --- | ---: | ---: |
| Business only | 12 | 36 |
| Store only | 12 | 36 |
| Matching business and store | 12 | 36 |
| Conflicting business and store | 0 | 48 |
| Neither, before and after selection | 0 | 48 |

All 240 outcomes matched. For valid selections, 60 ordinary foreign writes, 24 mixed customer bodies and 24 same-business cashier attempts on manager operations were denied. Both roles could create a local customer. Only a local manager could perform the four other writes.

Compared MySQL CHECKSUM TABLE after each request against the preceding state for employee_profile, employee_profile_history, membership, membership_role, membership_store_scope, membership_status_history, membership_role_assignment_history, booking_details, store_inventory, store_inventory_transaction and customers. No denied request changed these tables. Each permitted request changed state and matched its target query. Each business ended with six customers, three employee name and job title revisions, a cancelled booking, three incoming units and three sold units, leaving 100 available. This covers the listed API operations only.

## Live dual membership regression

Codex tested backend 92b9394 and dashboard 8a6fb5a with root 515c1fc plus context edits. Both application checkouts started clean. Ran ServerApplication on Java 17 with the compiled Maven classpath and H2 console disabled, and Vite on loopback. Fresh isolated MySQL 8.0.45 used db/bootstrap/mysql8-core-schema.sql, Flyway baseline 1 and migrations through V36. The demo seeder logged a HashMap entity error. Verified the seeded role catalog and inserted both synthetic businesses, stores, employee profiles and memberships explicitly. Services shut down after testing.

PowerShell Invoke-WebRequest used one login per role assignment. Each of nine cases requested /api/me/context and six GETs under /api covering employees/business/{businessId}, booking-details/store/{storeId} and store-inventory/{storeId} for both businesses. Repeated with Store Manager and Cashier reversed. All 18 contexts and 108 reads matched expectations.

| Selection per run | Manager business reads | Cashier business reads |
| --- | --- | --- |
| Manager business, store or both | 200 for all three | 403 for all three |
| Cashier business, store or both | 403 for all three | 403 for all three |
| Neither header, before and after switching | 403 for all three | 403 for all three |
| Alpha business with Beta store | 403 for all three | 403 for all three |

Unselected context returned both choices with zero roles and permissions. Conflicting headers denied context too. Manager received 60 permissions and cashier 15. Manager reads returned one employee and empty booking and inventory lists.

In-app browser sign-in without a saved selection showed Loading workspace and selected Alpha. The employee cannot clear the business while memberships are active. Alpha → Beta → Alpha in both role directions showed only the manager's employee row, empty Bookings and the Lots product selector for the manager. Cashier navigation omitted all three and direct links showed Access Denied. With both memberships suspended, /employee-management, /bookings and /manage-lots showed the personal dashboard with No active workspace. Restoring memberships selected Alpha with cashier restrictions. No protected writes or populated upgrade tested.

## Dual membership remediation

Backend fb746e3 with pending scope, membership, employee and V36 changes. Root 9580ee9 with pending context edits. Dashboard ba6cbdf with existing changes, untouched. Java 17 and Maven 3.9.9 compiled the working tree. The initial sandbox run stalled during OperationalAccessTest. The compiled rerun passed 73 tests with no skips using `mvn -o -Dtest=FlywayMigrationHistoryTest,UserScopeResolverTest,SecurityContextServiceScopeTest,EmployeeServiceTest,MembershipServiceTest,OperationalAccessTest surefire:test`.

Ran src/main/resources/db/migration/V36__membership_permission_overrides.sql directly on isolated MySQL 8.0.45 over shared memory with networking disabled. Minimal membership, permission and legacy override tables contained one grant and denial per account. Only the sole membership received a grant. All three memberships including the suspended one received denials. Both legacy tables archived rows for members only. This checks SQL behavior on a fixture. Full Flyway upgrade, authenticated endpoint replay and browser switching remain to verify.

## Dual membership isolation failed on V35

Local Java, fresh isolated MySQL through V35 and Chrome. One synthetic employee had Store Manager in A and Cashier in B. In the same browser session A → B → A hid and restored Bookings, Lots and Employee Management. The selected role in the workspace context changed correctly.

| Context | Employee, booking and inventory reads for B |
| --- | --- |
| B | All three returned 403 |
| A | All three returned 200 |
| No selection | Both roles appeared and all three returned 200 |

With A selected and with no selection, the B employee list returned one synthetic row. Booking and inventory lists were empty. A custom inventory read grant enabled B inventory. An explicit denial then blocked inventory in both businesses. User overrides are account-wide. No cross-business writes tested.

UserScopeResolver filters membership permissions for a selected business and combines them without selection. UserScopeContext.canAccessStore and canAccessBusiness use all accessible memberships. Retest both context cases and workspace switching after remediation. Single-membership results below do not cover this case.

Reversing the roles in a second fresh schema reproduced the failure. Cashier in A received 403 for A employee data. Selecting B as Store Manager or leaving the workspace unset returned 31 synthetic employee rows for A.

## Workspace isolation and live reassignment

Local Java, Chrome and fresh MySQL schema with Flyway V35. All actors belonged to business A only. Business Owner, Store Manager and Cashier each ran with defaults, custom grants and grants with explicit write denials. All 144 foreign reads (16 per profile) and 30 unassigned sibling-store reads (10 per cashier profile) returned 403 or 404. Coverage included business, stores, offerings, inventory, bookings, employees, orders, packages and business catalog. Rechecked foreign reads without workspace headers under grants. Foreign inventory additions returned 403 for all three roles.

Chrome cashier direct links to the foreign business, foreign product and unassigned store showed unavailable or access messages. With a real order open, an owner with the required delegation grants moved the cashier from Alpha to Beta via employee update. The original API session received 403 on 12 Alpha reads and 200 on 10 Beta reads. The stale Alpha header also failed. On focus refresh the open order cleared without changing the browser token. Alpha store, product and order links stayed blocked and Beta opened. Store lists followed the assignment both ways. Alpha inventory addition failed while revoked and succeeded after restoration. Explicit denial blocked order creation. Local output in ClappN/target/isolation-live.log is temporary.

## Three-role operational restrictions

Local Java, Chrome and isolated MySQL with Flyway V35. Synthetic Business Owner, Store Manager and Cashier sessions ran with seeded defaults, explicit feature grants and grants with explicit write denials. Each profile exercised active, store inactive, business inactive, membership inactive and membership suspended states. Each profile was restored before moving on.

The 14 routes covered bookings, master products and services, categories, employees, packages, both store offering lists, lots, product details, store details, orders, order details and POS. The 630 checks inspected notices, screen access and representative actions. A hidden or denied control was permitted where the account lacked access. These checks do not enumerate every possible permission subset or every button.

Across 39 restricted API scenarios, all 351 write attempts were rejected. HTTP 400 with inactive or unavailable messages accounted for 92 responses and HTTP 403 for 259. Operations covered stock additions, lot and booking creation, product and service offering edits, employee changes, package creation, order placement and order completion. No production data was used.

The first browser pass looked for Complete on collapsed orders and missed the active control for three profiles. The follow-up used a paid cash order and opened its row for all 27 applicable combinations. All 27 passed. Another 123 checks passed across accessible Store Details tabs for personnel, products, services, appointments and inventory. The combined report counts each order scenario once, for 753 results.

Dashboard typecheck, lint, production build and 90 tests passed. The new `src/common/OperationalControls.test.tsx` verifies disabled controls while an order stays expanded and package permissions change.

## Dashboard status controls

Local backend and isolated MySQL V35 with synthetic owner and cashier accounts. Headless Chrome verified the primary action on Bookings, Manage Products, Manage Services, Store Offered Products, Store Offered Services, Categories, Employees, Packages and Manage Lots. Switched from active to inactive store, inactive business and back to active while signed in. Checked the notice and disabled state on each page. POS also paused and resumed. Suspended and inactive cashier sessions showed the corresponding employee access message and recovered after reactivation.

Checked the new booking form with an inactive employee, an existing booking with unavailable staff (Confirm disabled, Cancel available), Store Details personnel and Product Details lot pricing (Edit Price disabled, Price History available). Employee membership status is mapped from the response so active employees show Deactivate. Tests exercised representative controls, not every action or role combination.

Dashboard typecheck, lint, build and 89 tests passed. The targeted Java run passed 27 tests. The status IDs in MeContextController are scoped to accessible records. Workspace changes refresh on focus and on the existing ten-second interval. The server remains authoritative between refreshes. No schema migration required.

## Operational status checks

Backend checks live in ClappN under `config/security/OperationalAccess.java` and `SecurityContextService.java`. The targeted Maven run including `OperationalAccessTest.java`, user scope, employees, bookings, inventory, offerings, catalog, pricing and order services passed 229 tests.

Isolated local MySQL, Flyway V35 and Java API verification used a synthetic owner and cashier. With active status, inventory additions, booking creation, product and service offering edits and employee changes succeeded. Repeated writes with an inactive owner business or store returned HTTP 400 with and without workspace headers. Authorized booking history remained readable. Switching the cashier membership to SUSPENDED and INACTIVE blocked the same token with HTTP 403 and prevented booking assignment. Restoring ACTIVE restored access.

The expanded API run also exercised product lot creation, business product updates and brand creation. Booking, product lot, brand and inventory transaction row counts remained unchanged after rejected writes. A missing business type in the synthetic master product caused a mapping error on the first attempt. The successful run used a linked business type.

Staff ID is the membership ID exposed by Employees. Unassigned bookings remain supported. Inactive store inventory can still be released internally by order cancellation. Shared brands and categories require an active workspace for scoped users. Global platform templates retain their existing administrator policy.

## Inactive store sales

On isolated MySQL with V35, Chrome showed the inactive notice at cashier login to POS and after deactivation during checkout. Owner API attempts to place, edit, confirm, record cash and complete returned 400 with the inactive-store message. History remained readable and the unpaid order retained its prior status. Reactivating restored the checkout and both mixed sales passed again. Direct order-item edits and deletion have separate unit coverage. External payment gateways were not exercised.

## Thermal receipt allocation

Local Java and isolated MySQL migrated to V35. Chrome verified cashier checkout, saved order and invoice shares, direct print and reprint for both mixed cases below. All eight PDFs had one page, the expected 58 or 80 mm width and matching amounts. Visually checked 58 mm direct and 80 mm reprint. No hardware print. Backend 75 targeted tests passed, dashboard 85 tests passed.

| Sale | Line | Discount including bill share | Bill share | GST | Payable |
| --- | --- | --- | --- | --- | --- |
| ₹881.68 | Product | ₹53.40 | ₹42.29 | ₹93.88 extra | ₹615.48 |
| ₹881.68 | Service | ₹32.80 | ₹21.59 | ₹28.52 included | ₹266.20 |
| ₹1,401.35 | Product | ₹85.39 | ₹13.51 | ₹50.70 included | ₹1,064.61 |
| ₹1,401.35 | Service | ₹13.63 | ₹3.62 | ₹51.37 extra | ₹336.74 |

## Mixed checkout line verification

ClappN/target/overview-verification-dfe03ea1/pos-mixcheck.ps1 and pos-mixcheck.mjs reached MIXCHECK_COMPLETE in Chrome against local Java and isolated MySQL V34. Verified cart unit prices, quantities, discount shares, GST modes and amounts, and line payables in preview, placed and paid states. One ₹575 product and one ₹299 service with ₹11.11 and 3.75% item discounts and 7.5% bill discount gave ₹615.48 + ₹266.20 = ₹881.68. Two ₹575 units and one ₹299 service with 6.25% and ₹10.01 item discounts and ₹17.13 bill discount gave ₹1,064.61 + ₹336.74 = ₹1,401.35. Product GST was split, first extra then included. Service GST was included then extra. Checked order and invoice API totals, payment, change, direct and reprinted receipt content. ClappN/target/CheckMixed.java verified eight single-page 58 mm and 80 mm PDFs. Receipts display item discounts and aggregate discounts without allocated per-line payables. No hardware printer used.

## Checkout cart items

ClappN/target/overview-verification-dfe03ea1/pos-cartlines.ps1 reached CARTLINES_COMPLETE on Chrome with isolated MySQL V34. Checked desktop and mobile layout and the ₹119.70 payable after ₹6 discount and ₹5.70 extra GST. Included split GST of ₹18.30 and guest without GST each retained ₹120 payable. Checked item values before placement, after placement and after cash payment, plus direct and repeat printing. Multi-line allocations and rounding covered by clapp-dashboard/src/features/pos/utils/checkoutLines.test.ts. Dashboard tests passed 83/83.

## Orders and cart panel

The latest layout supersedes the earlier visible catalog during payment. ClappN/target/overview-verification-dfe03ea1/pos-split.ps1 reached SPLIT_COMPLETE on isolated MySQL V34 with Chrome. Customer details occupied the catalog column and cash checkout occupied the cart column on the same POS URL. Verified mobile stacking, Back to cart, existing customer, new customer, guest, payment and receipt reprints. Dashboard passed 80 tests including the adjacent panel assertion in clapp-dashboard/src/features/pos/components/AdvancedPOSPaymentModal.test.tsx.

ClappN/target/overview-verification-dfe03ea1/pos-panel.ps1 reached PANEL_COMPLETE in Chrome on isolated MySQL V34. The POS URL, catalog element and left position persisted through payment. Checked the desktop panel, 390 px stacked layout, Back to cart, Done, customer and guest sales, expanded Orders, and direct and repeat receipt totals on both thermal widths.

ClappN/target/overview-verification-dfe03ea1/modern-orders.ps1 ran against local Java, Chrome and isolated MySQL V34. The included 9% GST case showed ₹9.91 included in ₹120. Desktop and 390 px layouts, existing invoices, missing invoice generation and repeat lookup were checked. Three orders retained three invoices. The print iframe loaded a PDF blob. No physical printer was used.

clapp-dashboard/src/features/orders/components/OrderBreakdown.test.tsx covers included and extra taxes, permission and scope. Dashboard tests passed 79/79, with typecheck, lint and build successful.

## Direct cash receipts

ClappN/target/overview-verification-dfe03ea1/pos-direct.ps1 and pos-direct.mjs reached DIRECT_COMPLETE on the local backend with isolated MySQL V34. Chrome tested the print button with a print spy and generated PDFs using print media. CheckDirect.java verified 12 single-page PDFs across direct receipts and invoice reprints on both widths. Paid, received and change were ₹126/₹200/₹74 for extra IGST, ₹120/₹150.75/₹30.75 for included split GST and ₹120/₹120/₹0 for the guest. Summaries matched, retrying payment preserved tender, and direct printing left order status unchanged without creating an invoice. No physical printer used.

92 targeted Maven tests and 75 dashboard tests passed. Regression coverage includes clapp-dashboard/src/features/pos/components/PaidOrderReceipt.test.tsx, utils/cashReceipt.test.ts and ClappN OrderServiceImplTest.

## Thermal receipts

ClappN/target/overview-verification-dfe03ea1/pos-thermal.ps1 and pos-thermal.mjs reached THERMAL_COMPLETE against isolated MySQL V33, local Java and headless Chrome. Existing customer with 5% extra IGST paid ₹126. New customer paid ₹120 including ₹9.15 CGST and ₹9.15 SGST/UTGST. Guest paid ₹120 without GST. Both widths passed contact, item, amount wrapping, payment and overflow checks. ClappN/target/CheckThermal.java confirmed one page per sample and widths of 57.83 and 80.09 mm. Visually checked both split-tax PDFs after fixing wrapping. No printer hardware tested.

clapp-dashboard/src/features/pos/components/ThermalReceipt.test.tsx covers preference persistence, invoice scope, redaction and totals. Dashboard passed 69 tests, type checking, lint and build. The targeted Maven run passed 72 tests including store contact restrictions in OrderControllerTest.

## POS billing snapshots

ClappN/target/overview-verification-dfe03ea1/pos-billing.ps1 and pos-billing.mjs reached BILLING_COMPLETE on local Chrome and isolated MySQL after Flyway V33. A cashier completed three ₹120 sales. Editing the existing profile before invoice generation preserved original contact details. Verified POS history, Orders, Order Details, Invoice tab, owner invoice list, downloaded PDFs and Chrome print media with PDF text extraction. New and guest sales matched too. After denying customer.read, cashier order and invoice APIs and invoice PDFs redacted contacts and retained Guest Customer. No hardware printer tested.

The billing-legacy.ps1 harness separately applied V33 SQL to copies of the isolated V32 orders and invoice tables. All three totals, nullable GST values and links matched. Labels were Customer #3, Customer #5 and Guest Customer with no invented contacts. No production data used.

71 targeted backend tests passed including OrderControllerTest in ClappN/src/test/java/biz/craftline/server/feature/ordermanagement/api/controller. 67 dashboard tests passed including clapp-dashboard/src/features/orders/components/BillingDetails.test.tsx. Type check, lint and build passed.

## POS customer history verification

ClappN/target/overview-verification-dfe03ea1/pos-customer-history.ps1 and pos-customer-history.mjs ran against isolated MySQL V32, local Java and Chrome. ClappN/target/history-live.log reached HISTORY_RUN_COMPLETE. Three paid, completed ₹120 orders retained the existing customer ID, new customer ID and null guest ID respectively. Owner order detail API returned the expected names, phones and addresses for both linked orders. Cashier POS history and Order Details omitted identity. Orders rendered IDs and Customer #N/A for guest. Invoice API, cashier Invoice tab, owner invoice list and three extracted invoice PDFs omitted contact details and Guest. Each PDF contained the correct order ID, product, INR and total. No cross-customer details appeared. StorePage.tsx and StoreTabRenderer.tsx have placeholder print handlers. No printer tested.

## Inline POS checkout

Verified clapp-dashboard/src/features/pos/pages/POSPage_refactored.tsx and components AdvancedPOSPaymentModal and POSCheckoutCustomer with Chrome, local ClappN and isolated MySQL through V32. Local harness ClappN/target/overview-verification-dfe03ea1/pos-customer-checkout.ps1 ran three ₹120 cashier sales. Orders 1 and 2 returned the selected and newly created customer IDs respectively. Order 3 had no customer ID. All three recorded cash. Checked Back to cart, inline rendering, name and normalized phone lookup, address autofill, saved address and exclusion of another store's matching name. Dashboard tests passed 65/65 including src/features/pos/components/POSCheckoutCustomer.test.tsx. Lint, type checking and build passed. Invoice rendering and mobile layouts were outside this run.

## One GST mode per POS line

Chrome used backend `fb746e3`, dashboard `ba6cbdf`, working-tree changes and fresh isolated MySQL V32. On the same ₹575 product row, switching from split 18% extra GST to included GST changed payable from ₹678.50 to ₹575.00 and showed ₹87.72 included GST. Selecting No GST showed no tax and left ₹575.00 payable. The server preview ignored dormant split rates in No GST mode and returned HTTP 400 for a combined `INCLUDED,EXTRA` mode.

Two orders with product and service discounts plus a bill discount were placed, paid, completed and invoiced. With 9% CGST + 9% SGST extra on the product and GST included on the service, subtotal ₹874.00 less ₹86.20 discounts plus ₹93.88 extra GST yielded ₹881.68 payable, with ₹28.52 GST included. With 2.5% CGST + 2.5% SGST included on the product and GST extra on the service, subtotal ₹1,449.00 less ₹99.02 discounts plus ₹51.37 extra GST yielded ₹1,401.35 payable, with ₹50.70 GST included. Both server previews, saved orders, Invoice tabs and PDFs matched. Invoice API rows retained one GST mode per item and the expected split rates, tax and discount amounts. PDF extraction confirmed both split rates and the matching GST and payable totals. No application code changes were required for this run.

## Saved POS draft coupons

Chrome verified coupon retention after reload against the local backend on fresh isolated MySQL V32 at `fb746e3` with dashboard `ba6cbdf` and working-tree changes. A cart-entered 10% coupon stayed attached to a two-unit draft. Replacing a ₹10 automatic promotion with a ₹15 one while the draft was parked changed the server payable from ₹216.30 to ₹211.05, with ₹39.00 discounts and ₹10.05 extra GST. The pending cash order persisted the new total and the coupon. A coupon entered in the payment dialog also survived cancel, save and reload. Pausing it while parked caused the resumed preview to report the code as ineligible. Clearing the code kept the ₹15 automatic promotion and produced a ₹110.25 payable with ₹5.25 extra GST, which the placed order matched. Saving and previewing did not consume promotion usage, and only applied promotions posted redemptions on placement. All 62 dashboard tests, TypeScript, lint and production build passed.

## Saved POS draft pricing

On dashboard `ba6cbdf` and backend `fb746e3` with working-tree changes, Chrome used a fresh isolated MySQL V32 database. A cashier applied a 5% bill discount to three ₹120 bangles with 5% extra GST and saved the draft. After reload the draft displayed ₹360.00 subtotal, −₹18.00 discounts, ₹0.00 included GST, ₹17.10 extra GST, and ₹359.10 estimated payable. Resuming verified the same breakdown against the server checkout preview and the same ₹359.10 on the paid order and invoice. Component tests also verified combined item and fixed bill discounts, included GST, and suppression of the estimated payable when a draft has an incomplete GST rate. All 62 dashboard tests passed.

The mixed-draft follow-up used the same revisions with working-tree changes and a fresh isolated MySQL V32 schema. A cashier with test-only `order.discount` and `store_service.read` grants saved and reloaded two product-and-service drafts. The first used split 18% GST extra on the product and 12% GST included on the service, a fixed product discount, percentage service discount, and percentage bill discount. The draft showed ₹874.00 subtotal, ₹86.20 discounts, ₹28.52 included GST, ₹93.88 extra GST, and ₹881.68 payable. The second used 5% GST included on two product units and 18% GST extra on the service, a percentage product discount, fixed service discount, and fixed bill discount. It showed ₹1,449.00 subtotal, ₹99.02 discounts, ₹50.70 included GST, ₹51.37 extra GST, and ₹1,401.35 payable. Both resumed carts preserved the GST settings and amounts, and both checkout previews matched the draft breakdown and the backend quote. The saved pending cash orders preserved the verified totals, item discounts, GST treatments and amounts, and quantities.

## POS and invoice currency

Chrome verified the exact `₹359.10` display in the discount dialog, cart, checkout preview, saved cash order and Invoice tab with the local backend and a fresh isolated MySQL V32 database. Invoice #1 returned a numeric total of 359.10 through the API. Its extracted PDF contained `Currency: INR`, `GST extra: 17.10` and `Total: 359.10`. The backend compiled, and the dashboard's 59 tests, TypeScript, lint and production build passed.

The follow-up Chrome run on fresh isolated MySQL V32 used backend `fb746e3` and dashboard `ba6cbdf` with working-tree changes. A cashier saved the three-bangle draft and reloaded POS. The Drafts tab showed the ₹360.00 item subtotal. Resuming restored the quantity, manual bill discount and GST settings and showed ₹359.10 in the cart and server checkout. The cashier left the cash order pending, reloaded POS, resumed it from the Orders tab, and paid ₹359.10. The pending and completed POS rows and the completed Orders page row all showed ₹359.10. A Business Owner in the same workspace saw ₹359.10 for the matching invoice in the invoice list. The cashier remained denied access to the invoice list. The Revenue and Average Order Value cards now use the shared INR formatter and were checked in the browser. All 59 dashboard tests, TypeScript, lint, and the production build passed.

## POS discount dialog GST estimate

`DiscountModal.test.tsx` covers the reported bill discount on three $120 bangles. A 5% manual discount reduces the subtotal from $360.00 to $342.00. The dialog shows $17.10 extra GST and $359.10 estimated payable. A separate item test verifies replacement of an existing fixed discount, isolates the item from other cart lines and verifies that included GST stays within payable. The checkout server quote still applies eligible coupons and promotions.

The same sale passed in headless Chrome against the local backend on a fresh isolated MySQL V32 schema, using backend `fb746e3` and dashboard `ba6cbdf` with working-tree changes. A seeded cashier received `order.discount` in the fixture, added three stocked Bangles, selected 5% extra IGST, and applied the 5% bill discount. The discount dialog, cart item and bill, server preview and saved cash order #1 all showed a payable of 359.10. Exact cash was recorded and the order reached COMPLETED and PAID. Invoice #1 returned a 360.00 subtotal, 18.00 discount, 17.10 extra GST and 359.10 payable. The browser Invoice tab and PDF matched the numeric totals. The initial currency-symbol discrepancy was resolved in the INR verification above.

## POS item GST and payable estimates

`CartSummary.test.tsx` exercises the live cart component with `useAdvancedCart`. Two $120 bangles at 5% extra GST show $12.00 GST and $252.00 payable. Quantity changes, included GST, missing and removed rates, manual bill discount allocation and rounding of split GST components are covered. The server payment preview test continues to verify coupon recalculation. The new cart estimate was tested in jsdom.

## Flyway V31 checksum mismatch

The local `clapp` schema had applied V31 with checksum `-1710797987`. The expanded source had checksum `2045905859`, which blocked startup. The IDE backend log recorded V32 successfully applying through normal startup, and a separate startup validated all 32 migrations with Hibernate schema validation and returned `UP` from `/actuator/health`. V32 recorded checksum `915919566`. All refresh rows that matched an account by email had an account ID after the upgrade. The independent restart preserved the account-security and refresh-token fingerprints and order and invoice counts.

The isolated MySQL run at backend `fb746e3` plus working-tree changes seeded a legacy token on V31, applied V32 during normal startup and passed 59 browser and API assertions, including token renewal and subsequent revocation. The 13 focused backend tests passed with `mvnw.cmd -o -Dtest=FlywayMigrationHistoryTest,*SessionServiceTest test`. `FlywayMigrationHistoryTest` locks both applied checksums.

## POS payment preview breakdown

Chrome used the local backend and a fresh isolated MySQL V31 schema. A cashier added a stocked $120 item, set 9% included GST and opened Proceed to Payment. The dialog automatically showed the $120.00 subtotal, $9.91 included GST, $0.00 extra GST, $9.91 item GST and $120.00 server payable. Order placement returned the same $120.00 total before the cash field appeared. The dashboard regression test verified the Bangles example and a new payable after changing the coupon. All 55 dashboard tests, TypeScript, ESLint and the production build passed.

## Immediate account and session revocation

The backend authenticates requests against the persisted account ID, session version, enabled, verified, lock and expiry state. Login, refresh rotation and revocation serialize on the account row. Account edits preserve verification, lock and expiry flags, and changing enabled or email invalidates existing sessions. Administrative revocation, logout and password changes invalidate both token types. Earlier session generations cannot terminate newer sessions through stale refresh or logout calls.

Against isolated MySQL, Chrome and API checks completed 59 assertions. Disabling the account blocked credential login and refresh and immediately returned HTTP 401 for context, Employees, Stores, Orders and token validation. The open dashboard signed out and discarded employee data. Re-enabling preserved security flags and permitted a fresh login, while pre-disable tokens stayed revoked. Administrator revocation denied issued tokens across independent sessions and signed out the browser. Ordinary refresh rotation, logout, password change and new login were also verified.

The initial isolated V30 upgrade verified that a persisted refresh token could renew with the backfilled account ID and be revoked with its issued access token. Legacy access tokens require renewal. The focused backend suite passed all 94 tests, including migration history, account flags, version checks and refresh handling. The account ID backfill now runs in V32 to preserve the applied V31 checksum.

## Account disabling and active-session revocation

Chrome verified the local backend at `fb746e3` and dashboard at `ba6cbdf` with working-tree changes against a fresh isolated MySQL V30 schema. A Business Admin remained signed in while a separate platform administrator disabled and re-enabled the account using `PUT /api/users/{id}`, then explicitly revoked refresh tokens using the administrator Auth endpoint. A separate employee API session provided an independent refresh token.

- Disabling persisted `enabled=false` and a fresh credential login returned HTTP 401. The existing access token still returned HTTP 200 for context, Employees, Stores and Orders. The independent refresh token returned HTTP 200 and minted a new access token that passed the same four protected reads. The signed-in browser's context poll returned HTTP 200, retained its original token, enabled flag, role and 36 visible employee rows.
- After re-enabling the account, administrative refresh-token revocation returned HTTP 200. All three tested refresh tokens returned HTTP 401. The original and independent access tokens still returned HTTP 200 for all four protected reads. The dashboard's next context poll also returned HTTP 200 and retained the existing session and rows.
- The harness accelerated only the browser's local token-expiry marker. The next background renewal cleared the stored access and refresh tokens and displayed the login form in about 40 seconds. The original signed JWT still passed protected reads after local sign-out. A new credential login succeeded after re-enabling the account, but the returned non-locked, non-expired and credentials-non-expired flags were all false. The old session had all three flags true. Source inspection identified that the update service copies those flags from a domain mapping that omits them.

Backend compilation, isolated startup and all verification steps completed. The account and refresh-revocation behavior is reproducible and remains open for remediation. This run verified reads and renewal, without waiting for the actual signed JWT expiration or changing credentials. No production database records or sessions were modified.

## No-active-business dashboard

Chrome verified the dashboard at `ba6cbdf` and local backend at `fb746e3` with working-tree changes using a fresh isolated MySQL V30 schema. A signed-in Business Admin with two memberships was suspended in A and recovered to B, suspended in B, reactivated in A, deactivated in A, reactivated in B, then removed from B using the employee soft-delete endpoint. The same access token was retained.

All three no-active-membership states displayed the new dashboard guidance and Profile link. No tenant metric cards, business shortcuts, store choices, or unauthorized data requests were present. Chrome's network listener observed zero tenant API requests and zero denied reads on the empty overview and after a browser reload. Direct access to Employees, POS, Stores and Orders remained denied in each state. Both reactivations restored the normal overview and workspace automatically.

Overview count requests use exact read permissions, including the case where order creation is permitted independently of order reads. Workspace store name requests require accessible stores and the store read grant, with the existing unrestricted administrator behavior preserved. The full dashboard suite passed 54 tests, including roleless and legacy role holders without businesses, standalone customer order access, partial read permissions and store name gating. TypeScript, ESLint and production build passed. Backend compilation and Flyway V30 startup passed.

## Active-session employee lifecycle verification

Chrome verified the local backend at `fb746e3` and dashboard at `ba6cbdf` with working-tree changes against a fresh isolated MySQL V30 schema. A seeded Business Admin with membership-derived grants initially held two active memberships. A separate platform administrator used the membership and employee APIs to suspend business A, suspend B, reactivate A, deactivate A, reactivate B and soft-delete B. All six changes and 16 browser states were verified with the same employee access token.

- Suspending A immediately denied its backend access while B retained its role and stores. The dashboard automatically recovered to B and showed its three scoped employee rows.
- With both memberships suspended, and again after deactivating or soft-deleting the final active membership, context returned zero roles, permissions, businesses and stores. Employees, POS, Stores and Orders showed Access Denied. The previously loaded rows and workspace choices cleared. Dashboard totals displayed zero and business shortcuts were absent. The personal Profile screen remained accessible because the account was still authenticated.
- Reactivating A and later B automatically restored the corresponding store workspace, navigation and scoped employee rows. The other, inactive business remained denied. Both membership records were inactive at the end, preserving employment history.

In each zero-membership state the dashboard still requested Orders and Stores counts without the corresponding grants. Both reads received HTTP 403 and no business data was returned. Follow-up is to gate the dashboard metric requests and provide a clear no-active-business state. The test covered membership-derived permissions with the user account enabled. Account-level disabling, explicit account-level grants and physical deletion of membership records were outside this run.

## Active-session permission and workspace synchronization

The dashboard at `ba6cbdf` with working-tree changes now refreshes the server context every ten seconds while visible, on window focus and visibility restoration, and after access-denied API responses. The refresh resolves any invalid workspace using explicitly scoped context calls before updating the selection. Unchanged grants preserve the current route and user state. Changed grants or workspace selections reload route contents.

Chrome and the local backend at `fb746e3` with working-tree changes verified three administrator changes against a fresh isolated MySQL V30 schema while the employee stayed signed in. The original Business Admin account had 36 Employees rows open at Alpha. Changing it to Cashier with Alpha and Beta immediately denied Employees on the backend. Within 7.95 seconds the open screen showed Access Denied, the old rows disappeared and the sidebar and picker updated. Removing Alpha while POS was open recovered Beta in 9.39 seconds and sent a new Beta catalog request. Restoring Business Admin and Business-wide scope reopened the permitted Employees route, restored its eight scoped rows and all three store choices in 9.59 seconds. Cross-business requests stayed denied. All five browser states retained the same access token, with neither a page reload nor a manual permission refresh.

The complete dashboard suite passed all 50 tests, including automatic context polling, unchanged state preservation, revoked-store fallback, focus and denial-triggered refresh, and updates when shared session storage was already refreshed. TypeScript, ESLint and the production build passed. The build retained an existing bundle-size warning. Backend compilation and isolated Flyway V30 startup passed.

## Already signed-in employee role and store changes

Chrome ran against the local backend at `fb746e3` and dashboard at `ba6cbdf` with working-tree changes and a fresh isolated MySQL V30 schema. The same employee remained authenticated as a separate platform administrator saved three changes using the Employees API. Twelve browser observations confirmed the access token remained unchanged throughout.

- Business Admin at Alpha was changed to Cashier with Alpha and Beta selected. The next context read returned CASHIER and both assigned stores. The original token immediately received HTTP 403 from Employees and Gamma, while Beta remained accessible. The open Employees screen retained 36 previously loaded rows and its navigation link. Re-entering the page produced an HTTP 403 loading error. Profile's Refresh permissions from server updated the sidebar and store picker, blocked Employees through the route guard, and left POS available.
- Removing Alpha while POS was open immediately denied the old workspace and direct Alpha reads. The screen retained its old store and loaded catalog. Profile refresh failed to replace the revoked workspace. A browser reload recovered Beta, the only remaining store, using the same token.
- Restoring the Business Admin role and Business-wide access immediately authorized Employees and Gamma on the backend. The browser still showed Cashier and denied Employees until the Profile refresh, which restored the original role, all three store choices, navigation and the scoped Employees list. The foreign business remained denied.

The live backend checks passed. The dashboard synchronization gap remains open. This run checked navigation, screen state, loaded data and subsequent reads within a short-lived session. Token expiry and write actions were outside the run.

## Employee role transitions and access

Chrome used the local backend at `fb746e3` and dashboard at `ba6cbdf` with working-tree changes and a fresh isolated MySQL V30 schema. A platform administrator changed one employee through the Employees form, preserving existing delegation restrictions. A new sign-in followed each of the four saved role and scope changes. The initial Business Admin held Alpha, Beta and Gamma with 50 resolved permissions and 18 of 22 top-level screens accessible. Store Manager was saved with Alpha and Beta, resolving 60 permissions and 17 screens. Business Manager restored all three stores and resolved 28 permissions and 14 screens. Cashier was saved with Beta only and resolved 15 permissions and eight screens. Restoring Business Admin and Business-wide returned the original store set, exact permission set and 18 screens.

The form rejected both transitions from business-level to store-level roles until a store was selected. The server returned matching role IDs, store assignments, workspace choices and store detail access after every save. The unassigned stores and another business returned HTTP 403. The matrix covered 125 browser screen observations across all five states, including Store Details, with 83 opened and 42 denied. No denied screen appeared in navigation. All observations matched expectations. Backend compilation succeeded before the final run. This verification covered fresh sign-ins and screen entry with supporting reads.

## Required stores for Store Managers and Cashiers

Chrome verified the dashboard at `ba6cbdf` and backend at `fb746e3` with working-tree changes using a fresh isolated MySQL V30 schema. An owner opened a Store Manager and Cashier in the Employees form. Both showed Business-wide disabled, an explanation, and the current stores checked. Unchecking all stores blocked the save with a validation message. Direct empty-store requests to both the Employee and Membership update endpoints returned HTTP 400 and preserved the saved role and store sets. Selecting Alpha and Beta saved successfully and the employee appeared in the Beta filter. The Business Owner retained Business-wide selection.

An isolated platform administrator also attempted to change an unscoped membership to each restricted role through both update endpoints. Each returned HTTP 400, preserving the original membership. All 73 focused backend tests and four dashboard employee tests passed; TypeScript and targeted ESLint passed. Existing unassigned employees require a selected store on their next edit. No existing database records were changed by this verification.

## Store Manager and Cashier assignment access

Chrome used the local backend at `fb746e3` and dashboard at `ba6cbdf` with working-tree changes and a fresh isolated MySQL V30 schema. A business owner edited a single-role Store Manager and a single-role Cashier in the Employees form. Each employee signed in after the owner saved Selected stores (Alpha and Beta), Business-wide, then Selected stores again. The workspace picker, resolved scope, store list, and store detail reads agreed. Alpha and Beta were accessible in the selected states. Business-wide left no store choices and returned HTTP 403 for each checked store. Gamma and the other business stayed inaccessible throughout. Store details for denied stores showed “Store not found” after the backend denied the reads.

The 22 top-level routes were checked per role in both assignment modes. Store Manager opened 17 and was denied Business Types, Business Directory, Privileges, User Role Permissions, and Promotions. Cashier opened Dashboard, Stores, Product Management, Store Offered Products, POS, Orders, Customers, and Profile. The other 14 top-level routes, including Invoices, were denied. Those screen outcomes and the resolved role permission sets stayed the same across modes. Screens such as POS could open even when the employee's store list was empty. The run verified navigation and supporting reads across 106 observations, with 62 opened and 44 denied.

## Edited employee sign-in and workspace access

Chrome used the local backend at `fb746e3` and dashboard at `ba6cbdf` with working-tree changes and a fresh isolated MySQL V30 schema. The owner edited the same seeded employee through the Employees form, then the employee signed in again after each save. The employee held the Business Owner role throughout. Selected stores exposed Alpha and Beta in the workspace picker and the store list. Business-wide added Gamma. Returning to Selected stores removed Gamma again. The active workspace endpoint and store detail API returned HTTP 200 for allowed stores and HTTP 403 for inaccessible stores. The other business was outside the employee's scope in every sign-in.

All 22 top-level screens were checked in the Selected stores and Business-wide states. Nineteen opened in both states, including Dashboard, Business Directory, Stores, Users, Employees, User Role Permissions, Products, Services, Lots, Categories, Store Offered Products, Store Offered Services, POS, Orders, Customers, Bookings, Packages, Invoices and Profile. Business Types, Privileges and Promotions were denied in both. Store Detail checks confirmed permitted stores loaded and inaccessible stores displayed “Store not found” after HTTP 403 responses. A final subset ran after restoring Selected stores. In total, 55 browser screen checks matched expectations, with 44 opened and 11 denied. This run covered screen entry and supporting reads.

## Employees multi-store edit form

Chrome used the local backend at `fb746e3` and dashboard at `ba6cbdf`, both with working-tree changes, and a fresh isolated MySQL V30 schema. A business owner opened a business-wide employee from the Store 2 workspace, saw the stores they could manage, and selected Store 1 and Store 2. Selected-stores mode rejected a save with no chosen stores. The list and both store filters reflected the new assignment, and the Business-wide filter excluded the employee. Reopening preselected both saved stores. Switching the same employee back to Business-wide restored the row in that filter, both store filters and both active store workspaces. The employee's role IDs remained the same, and the second business showed only its own employees.

The run passed ten exact browser row-set checks and the empty selection check. The 71 focused Maven tests include preservation of roles and denial when a store-scoped editor attempts to remove assignments outside their scope or grant business-wide scope. The four dashboard employee tests, TypeScript, and targeted ESLint passed.

## Employees role and store assignment changes

Chrome verified 16 exact row sets on a fresh isolated MySQL V30 schema using dashboard `ba6cbdf` and backend `fb746e3` with their working-tree changes. A two-business owner edited seeded business-wide and multi-store employees through the Employees form. Changing the multi-store employee's role preserved both stores. Changing the business-wide employee's role preserved business-wide scope, then assigning Store 2 moved the employee to that filter. Changing the multi-role employee's store preserved both roles and removed the employee from the old store filter. Rows displayed the changed role and store assignments on save.

Through `PUT /api/memberships/{id}`, the same owner assigned two roles while retaining both stores, restored the two-store assignment, and cleared the other employee's store set to restore business-wide scope while preserving the role. The browser confirmed both restored scopes on reload in each active store and isolated the second business. The Employees form uses single-choice role and store fields, while the Membership endpoint accepts complete sets.

The dashboard employee suite passed all four tests, TypeScript passed, and ESLint passed for both edited components. The Maven employee and membership suites passed all 57 tests, including a regression through the request mapper for omitted and empty sets.

## Employees search and assignment filters

Chrome verified 14 exact row sets against the local backend and a fresh isolated MySQL V30 schema. A two-business owner viewed 36 employees in business A. Trimmed case-insensitive name and email queries each found the expected employee; an employee-code prefix returned both matching records. A secondary role returned two employees, and combining it with Store 2 retained the multi-store member. Store 2 returned eight employees including business-wide members of the same business. The Business-wide filter returned five. A non-matching combined search returned zero, and Clear filters reset search, role and store to restore 36. With Store 2 active, its scoped list returned eight, and the multi-store employee was searchable. Switching to B reset the filters and showed its two business-wide rows. Backend employee tests (37), dashboard employee tests (4), TypeScript and ESLint passed.

## Employees workspace switching regression

Chrome tested the live backend (fb746e3) and dashboard (ba6cbdf), both with workspace changes, against a fresh isolated MySQL V30 database. A seeded business owner held membership in businesses A and B. Each visible employee row, page count and business ID matched the scoped employee response across A all stores (36), A1 (36), A2 (8), B all stores (2), B1 (2), and back to A (36). A's business-wide employee appeared in both stores. Its A1+A2 employee appeared in A2 even though the API's representative store ID was A1. The A1-only employee was absent from A2. Neither business displayed the other's employees. The existing local database was outside this run.


## Flyway production hardening and forward schema alignment

Compared fresh MySQL V29 with the existing local schema. Confirmed Hibernate-created differences in invoice GST precision, customer text widths and workspace indexes, and booking note capacity. V30 widens invoice GST rates to DECIMAL(40,4), retaining the 36 integer digits of the legacy DECIMAL(38,2), and widens text lengths and adds missing leading workspace indexes. Historic V1–V29 SQL checksums were verified against the live history and retained. The metadata audit also found legacy employee and business columns and some customer/refresh-token timestamp/default differences; they were left in place because they did not prevent validated startup and removal or conversion requires a separate data and compatibility review.

Normal Dev, MySQL integration and production startup now validate using Flyway and Hibernate, with automatic baseline, out-of-order migrations and clean disabled. Production inherits nonblank auth rate-limit defaults. New databases use the checked-in bootstrap and an explicit V1 baseline. The CI MySQL job opts into baselining only for its disposable, bootstrapped schema, and uses Hibernate validation. The Flyway migration test locks all 30 verified checksums and rejects malformed, duplicate or missing versions. Maven Flyway uses the backend's Flyway version and explicit connection settings.

Two isolated MySQL schemas rejected automatic adoption of the untracked bootstrap, then explicitly baselined and advanced from V26 to V30. One had a legacy component-rate column. Both verified checksum preservation, split-rate type alignment and retention of the legacy invoice fixture. Production-profile backend initialized Flyway at V30, passed Hibernate validation and reported readiness UP; sandbox mail was configured in log mode and no SMTP credentials were used. Full production mail/payment integration and the actual production database were outside this check. Thirty focused backend tests passed. Maven Flyway validate independently passed all 30 migrations against the existing local V30 database. No Flyway repair was used.

The running local development backend automatically restarted when build resources changed and applied V30 at 14:09:22. Its subsequent startup confirmed all 30 migrations valid and both application and database health UP. All nine existing catalog, order, GST and invoice table fingerprints matched the earlier V29 snapshot. No deployment was performed.


## Existing local clapp database V29 startup and data preservation

Verified 2026-12-20 against the owner-authorized existing MySQL 8.0.45 clapp database on port 3306. Its actual normal startup log recorded validated migrations and advancement from V26 to V29 at 13:36:55–56; V28 invoice identity and V29 split-GST fields were present. The live Flyway history recorded successful V26, V27, V28 and V29 with checksums 1390778790, -1759132911, -1246802542, 926636729 respectively. The compiled and source migration checksums matched. The normal backend on port 9090 reported UP with database UP.

Ran a second verification instance at loopback port 19091 with the existing clapp datasource, Flyway validation enabled, Hibernate ddl-auto=validate, read-only connection pool and application seeding disabled. At 13:55:33 Flyway validated all 29 migrations and confirmed V29 was current, with no migration necessary. Hibernate and startup succeeded; actuator health and DB were both UP. The temporary instance was stopped; the original port 9090 instance remained UP. No repair was executed.

Read-only consistent snapshots before and after this verification startup compared all fields ordered by ID in ten tables, using SHA-256 row fingerprints and counts. All fingerprints and summaries were identical, including the entire flyway_schema_history. Preserved 21 business products, 13 business services, 70 store offered products, 41 store offered services, five price rows, nine orders, 25 order items, four invoices and eight invoice items. All four invoices predated V29. Eight order items had existing GST amount and split-rate fields; no order items had positive GST. Catalog GST defaults were unconfigured, and there were no populated new-format GST invoice snapshots to reconcile. No synthetic sales, GST values or invoice records were created in the user's database.

The actual V29 upgrade preceded the verification session, so no real pre-V29 row fingerprints exist. The observed live startup log and existing migration history establish the completed upgrade; the before/after comparison establishes preservation across the additional validation startup. Nonzero GST invoice snapshot preservation during V26-to-V29 migration was previously demonstrated on isolated legacy fixtures. The real preexisting split-rate columns are nullable DECIMAL(38,2), which the existing development schema had already provisioned and V29's conditional additions preserve. Actual Hibernate validation passed.


## Flyway V26 checksum and forward GST migration

The owner supplied a development startup log for MySQL clapp at port 3306. Flyway reported V26 checksum 1390778790 applied and 768943116 resolved. A CRC32 comparison using Flyway's line-wise checksum format showed that the first eleven lines of V26 produce exactly 1390778790; the appended split-component ALTER TABLE produces the newer checksum. Restored V26 to the matching original SQL and moved the CGST/SGST invoice snapshot columns to V29. V29 checks column presence independently before adding each nullable DECIMAL(10,4) field.

Verified 2026-12-20 in two fresh isolated schemas on port 34983. Each was migrated to original V26, verified against checksum 1390778790, and seeded with a legacy invoice snapshot. One schema also had a preexisting cgst_rate field to exercise the conditional upgrade. Both upgraded to V29, retained original V26 schema history and legacy invoice data, and exposed both component columns at scale 4. Flyway validation passed. The backend started against the upgraded database with Hibernate validation and the manual discount permission denial test returned 403 for both preview and placement. Maven process-resources copied the updated migrations successfully.

The user's existing clapp database at port 3306 was not opened or modified. It will apply the forward migration during its next normal backend startup with Flyway enabled. No Flyway repair was used. The isolated harness is target/overview-verification-dfe03ea1/gst-migration-upgrade.ps1 and VerifyGstMigrationUpgrade.java.


## Manual discount role and workspace authorization

Verified 2026-12-20 against backend fb746e3 and dashboard ba6cbdf plus pending changes, using two fresh isolated MySQL V28 schemas and Chrome. Initial matrix exposed a cross-business permission aggregation gap for a user with order.create in A and order.discount in B. Requests with A headers or omitted headers could preview and place a manual-discount order in B despite missing B checkout permission. The fix requires order.create in the target store's owning business for manual placement and order.create or coupon.read in that target business for manual preview, in addition to order.discount. Both checks run before resolving prices or promotions.

Final matrix passed 99 direct API assertions across nine role/permission phases and 45 browser control assertions. The account roles and test-only user overrides were changed exclusively in isolated fixtures.

| Role or combination | Manual preview | Manual placement | POS manual controls |
|---|---|---|---|
| BUSINESS_OWNER default | Allowed | Allowed | Enabled |
| STORE_MANAGER and CASHIER defaults | Denied | Denied | Disabled; ordinary checkout works |
| STORE_MANAGER or CASHIER with custom order.discount | Allowed | Allowed in assigned stores | Enabled |
| Owner explicit denial, or allow plus deny on owner/cashier | Denied | Denied | Disabled |
| order.discount without order.create or coupon.read | Denied | Denied | POS access denied |
| order.discount and coupon.read without order.create | Allowed | Denied | POS access denied |
| Dual-business owner A, manager B without B discount grant | A allowed / B denied | A allowed / B denied | Switch reflects current grant |
| B custom discount grant without B checkout or preview grant | Denied regardless of A or absent headers | Denied | B POS access denied |
| B custom discount and coupon.read only | B preview allowed | Denied regardless of A or absent headers | B POS access denied |
| B custom order.create and order.discount | Allowed in assigned B store | Allowed in assigned B store | Enabled |

Unassigned A3 for store manager, A2 for cashier, foreign business direct requests, mismatched business/store headers and forged store headers returned 403. Explicit target A2 was allowed when the manager held assignments for both A1 and A2, while using the A2 catalog, order and inventory. Active workspace selectors narrow lists and permissions; direct actions validate access to the specified target and check its owning business permission. Each successful manual test placed at the verified amount and restored stock on cancellation. Rejections did not create orders or alter stock. Cash-order update could not alter monetary fields, and legacy unentitled discount claims and retry returned 409. Ordinary checkout and coupon-only input remained usable when manual discount permission was denied.

105 focused backend tests passed, including new target-business manual placement and preview authorization tests. No production data or role definitions were edited. Runtime harness: backend target/overview-verification-dfe03ea1/manual-permissions-fixed.ps1, manual-permission-matrix.mjs and manual-permission-browser.mjs.


## Manual product and bill discounts, rounding and mixed GST

Verified 2026-12-20 on backend fb746e3 and dashboard ba6cbdf plus pending changes, using Chrome and a fresh isolated MySQL V28 schema with Hibernate validation. Reproduced the original rejection of manual discounts above promotion entitlement. Owner approved the dedicated order.discount permission with manual discounts applied after eligible promotions and before GST. The permission catalog grants it to BUSINESS_OWNER and SYSTEM_ADMIN by default, with other roles requiring an explicit grant. An ungranted cashier received 403 for both manual preview and placement, with no new order. A test-only direct permission grant then enabled both POS manual sales.

| Scenario | Subtotal | Product line discount | Service line discount | Bill discount | Included GST | Extra GST | Payable |
|---|---:|---:|---:|---:|---:|---:|---:|
| Fixed product 11.11, service 3.75%, bill 7.5%; product split 18% extra, service IGST 12% included | 874.00 | 11.11 | 11.21 | 63.88 | 28.52 | 93.88 | 881.68 |
| Product 6.25%, service fixed 10.01, bill fixed 17.13, stacked with product 10% coupon and 25 automatic bill promotion; product IGST 5% included, service IGST 18% extra | 1449.00 | 178.48 | 10.01 | 42.13 | 44.71 | 50.30 | 1268.68 |

Case one: 3.75% of 299 rounded to 11.21, and 7.5% of 851.68 rounded to 63.88. Bill allocated 42.29 product and 21.59 service. Discounted GST bases were 521.60 and 266.20; total discount 86.20 and total GST 122.40.

Case two: coupon 115.00, promotional bill shares 19.40 product and 5.60 service, then manual line discounts 63.48 and 10.01, then manual bill shares 13.20 and 3.93. Discounted GST bases were 938.92 and 279.46; total discount 230.62, total GST 95.01. Promotion redemptions recorded precisely 115.00 and 25.00, without manual amounts.

Both browser previews and independent API quotes, persisted order line types and amounts, cash settlement with 2.00 change, stock, invoice API, invoice tab and extracted PDF matched. Only three physical products sold; the two service units did not reserve stock. Final product inventory was 5 total, 2 available, 3 sold, 0 blocked. An invalid manual percentage greater than 100% was rejected on both preview and checkout. The new shared calculator unit tests cover rounding, stacked promotions, and invalid/excessive discount values.

Checks: 84 focused backend tests passed, including RBAC consistency, manual pricing, order, promotion, GST and invoice tests. Final dashboard verification passed 48 tests, lint, typecheck and build, including a local rounding regression. The promotion-only mixed GST, invoice and FEFO promotion/cancellation regression passed in a separate fresh isolated schema. The isolated harness was target/overview-verification-dfe03ea1/pos-gst-manual-verified.ps1 and pos-gst-manual-verified-browser.mjs. No production database was touched.


## Mixed product and service checkout, GST and invoices

Verified 2026-12-20 using paired backend fb746e3 and dashboard ba6cbdf plus pending changes with Chrome, fresh isolated MySQL V28 and Hibernate validation. Catalog defaults were configured via the business owner. The cashier had test-only store_service.read and selected both offerings, deliberately with equal numeric IDs. The first sale used their configured rates; the second changed the cart rates without changing the catalog. Both POS and API promotion quotes, the persisted order, receipt, invoice API, invoice tab and extracted invoice PDF reconciled against independently calculated amounts.

| Case | Subtotal | Line discount | Bill discount | Included GST | Extra GST | GST total | Payable |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2 products at 575, 2 services at 299; product CGST 9% + SGST 9% extra, service IGST 12% included | 1748.00 | 115.00 | 25.00 | 63.09 | 183.44 | 246.53 | 1791.44 |
| 1 product at 575, 2 services at 299; product IGST 5% included, service IGST 18% extra | 1173.00 | 0.00 | 25.00 | 26.80 | 105.35 | 132.15 | 1253.35 |

For the first sale proportional bill discount shares were 15.85 product and 9.15 service, leaving discounted prices of 1019.15 and 588.85. Extra components were 91.72 each, and included tax was 63.09. The second sale allocated 12.25 and 12.75, giving 26.80 included and 105.35 extra; only extra GST increased payable. A product-only 10% coupon did not discount the service despite equal offering IDs. Both cash transactions returned 2.00 change. Product stock began at 13 total, 10 available, 3 sold, 0 blocked; after the second purchase it had 7 available, 6 sold, 0 blocked, and selling price rolled to 625. Service quantities did not reserve physical stock.

Fixed overlapping product/service identity in POS selectors and invoice snapshots. V28 adds invoice item type and name, preserving legacy nullable values and differentiating new rows of equal numeric IDs. The mixed invoice regression checks distinct types/names, line rates, discounts, GST and totals. New PDF unit test extracts product and service labels and total amounts. The order invoice tab now displays the persisted discount, included and extra GST, and line mode, rate and amount.

Checks passed: 81 targeted backend tests (checkout, order, catalog price resolver, promotion and invoice tests), 47 dashboard tests, lint, typecheck and production build. The prior FEFO promotion/cancellation API regression passed within the same isolated run. Harness: backend target/overview-verification-dfe03ea1/pos-gst-mixed.ps1 and pos-gst-mixed-browser.mjs, using local MySQL and Chrome only. No production database or role definitions changed.


## Catalog GST defaults, POS and invoice verification

Verified 2026-12-20 against local backend fb746e3 and dashboard ba6cbdf plus pending changes, using an isolated clean MySQL schema with V27 migrations successful and Hibernate validation. Business owner edited product and service GST in Chrome, saved split 8% + 8% extra and 18% included IGST respectively, and saw both preview labels. The product retained its 16% default when an old-client update omitted GST. A cashier with product read and test-only store_service.read saw the defaults automatically in POS. The earlier run without the service grant displayed products only. Platform-template updates were denied for the business owner; business-owned fixtures verified the permitted path.

Product: the cashier changed both split components to 9% for that line, sold three units at the 575 FEFO price, applied 197.50 total discount and paid 1,802.46 including 274.96 extra GST. Stock reconciled and the next price 625 appeared. Invoice API and extracted PDF matched tax, discount and total. Product catalog remained at 16%.

Service: the cashier used the configured 18% included IGST directly. The preview and paid order agreed at 299.00 payable with 45.61 included GST, zero extra. Invoice generation, API and extracted PDF matched both amounts. Explicit NONE persisted when the owner cleared the configuration. The previous discounted inclusive product and FEFO promotion/cancellation regressions also passed.

Checks: 85 focused Maven tests (CheckoutGstTest, BusinessProductServiceImplTest, StoreOfferedServiceDTOMapperTest, OrderServiceImplTest, invoice and store-offering service tests), dashboard TypeScript, ESLint, production build, 47 Vitest tests including the new cart default/override regression, and both source diff checks. The live harness ran from the backend target directory via pos-gst-defaults.ps1 with Chrome and verified PDFs. No production database or role definitions were modified.


## POS GST, promotion discounts, cash and invoice snapshots

Fresh local MySQL V26, backend fb746e3 and dashboard ba6cbdf plus pending changes. Chrome entered GST extra and 9% CGST plus 9% SGST/UTGST per product. FEFO subtotal 1,725.00 less coupon 172.50 and automatic cart discount 25.00 gave 1,527.50. Each GST component rounded to 137.48 and the quote, saved order and paid invoice agreed at 1,802.46. Underpayment was rejected, excess tender returned 2.00 change, and the next FEFO price appeared without reloading. The PDF contained discounts, extra GST and total.

The included IGST API sale used 625.00 less a 62.50 coupon. Rule 35 extracted 85.81 from 562.50. Extra GST was zero. Checkout ignored injected tax amounts, retained 562.50 payable and persisted the computed tax. The invoice API and extracted PDF text matched. The mixed-mode unit test covers proportional bill discount allocation and component rounding. The earlier untaxed FEFO, cash and cancellation regression also passed. Seventy targeted backend tests, 46 dashboard tests, lint and TypeScript passed.

## POS priced-lot rollover, cart and cash checkout

Fresh isolated MySQL V25 on backend fb746e3 plus pending changes and dashboard ba6cbdf plus pending changes. The first 525 lot sold out on a three-unit sale spanning two lots. Checkout saved 1,575 subtotal, 157.50 line discount, 25 cart discount and 1,392.50 payable. Stale-price checkout returned PRICE_CHANGED without reserving more stock. Cancelling a subsequent reservation restored the 575 price.

Chrome added three units at 575, entered the 10% coupon in the cart and verified it carried into checkout. The server preview and saved cash order both showed 1,527.50 from 1,725 subtotal less 172.50 line discount and 25 cart discount. Underpayment was refused, resuming cash recording showed 2.00 change, and the order completed with a valid PDF invoice. POS refreshed without a reload and selected the later 625 priced lot despite an earlier unpriced lot still in stock. The catalog detail selected the same price. MySQL-backed API reads confirmed the 575 lot had sold all four units and the offering had 13 total, 7 available, 6 sold and zero blocked. The focused cart regression covers percentage and fixed line discounts after quantity changes.

## Priced FEFO selection and initial lot selling price

Fresh isolated MySQL V25 on backend fb746e3 plus pending changes verified fallback 499 with only an unpriced lot, then 645 from the later priced lot on the offering list, Product Details API and checkout. Invalid initial price returned 400 and rolled back the lot and inventory change. Styled Chrome on dashboard ba6cbdf plus pending changes saved purchase cost 120 and selling price 700 from Manage Lots and verified both via the backend. All 24 targeted backend tests and 45 dashboard tests passed. Dashboard lint and TypeScript passed.

## Existing store lot linkage audit and isolated repair

Read-only audit of the configured development MySQL database found 33 lots with zero missing offerings, null lot stores or offering-store mismatches. Across 85 prior isolated schemas, the only mismatches were two copies of the intentional cross-business fixture. The historical repository dump also had a matching link for its single lot.

Fresh isolated MySQL V25 and backend fb746e3 plus pending changes verified a known-target test repair. The transaction moved six units from the legacy inventory key to the correct offering and kept the original lot ID and its price row. The backend lot and aggregate inventory reads agreed on 8 total, 6 available and 2 sold. Offering list and detail both selected 630 from the repaired FEFO lot, and offering price history returned that original price. The configured development database was read-only throughout.

## Store offered product lot linkage and selling prices

Fresh isolated MySQL V25 and Chrome verified cross-store lot rejection, exclusion of an existing mismatched lot, and distinct lot/offer IDs with a foreign numeric collision. The listing and detail agreed on 499 catalog fallback, 525 initial lot selling price and 575 replacement. The history showed both versions and the closed validity period. A separate unpriced offering displayed 321 after setting its first lot price. Product orders, reviews and read-only price history passed. 39 targeted backend tests and 45 dashboard tests passed, along with lint and TypeScript.

## Product Details live activity and workspace scope · 2026-12-20

Dashboard `ba6cbdf` and backend `fb746e3` plus pending changes. Fresh isolated MySQL applied V25 successfully. Chrome verified actual store name, two Alpha reviews averaging 4.0, one Alpha product order with quantity 2 and line amount 190 after its 10 line discount. The fixture included a same-numbered service in the order, a separate service-only order and a Business B product order. Neither unrelated order appeared. The first run found that a business-wide owner retained an old offering when switching stores; the rerun rejected the mismatch in the new endpoints (403) and displayed a different-workspace message in Product Details. Business Owner, Assistant Manager with seller/order denies, Business Admin with an offering-read deny, Store Manager with a store-read deny, Business Manager with an order-read deny, and System Admin in Business B passed. The latter received only B's review and product order; Alpha was rejected. Twelve direct denied API calls returned 403. Seller and Orders controls used separate grants, and offering-only readers could still see reviews. Review fixtures were inserted only in the isolated database. No review submission workflow exists yet. Backend offline compilation, dashboard lint, TypeScript, production build and the existing 43 tests plus two paid-sales tests passed.

## Catalog direct Add regression · 2026-12-19

Dashboard `ba6cbdf` and backend `fb746e3` plus pending changes. Fresh isolated MySQL V24. Chrome used the real list Add buttons for store-offered product and service (the prior run used Store Details deep links). The workspace was prefilled, all eight create/edit flows and live previews passed, both offering creates returned 201, and the uploaded thumbnail, fallback pricing, offering-only detail access and missing-product recovery passed. Observed catalog, directory, image upload and inventory calls returned 200/201, with the expected 400 on the intentional missing-product request. The desktop run verified API behavior using direct DOM controls. The initial mobile runner had incomplete Tailwind generation because its working directory was the backend, so its hit-test failure was invalid. A corrected Vite runner from the dashboard directory passed all eight forms and previews at 390×844, with hit-tested Add/Edit/Save and detail navigation controls. Both offering creates returned 201, all expected lookup and update calls returned 200, the intentional missing-offering request returned 400 and recovered, and the thumbnail rendered in preview and detail. Responsive dialogs use constrained shared scrolling, and the offering lists default to cards at phone widths. Lint, TypeScript, all 43 dashboard tests and production build passed; the build retains its existing large-chunk warning. Physical-device testing and the Product Details sample seller/order/review data remain open.

## Catalog create/edit previews and Store Offered Product details · 2026-12-19

Chrome verified product, service, store-offered product and store-offered service creation and editing against the local backend on fresh isolated MySQL V24. The regression used separate create/update grants on the master catalog, edited seeded Alpha offerings and created Beta offerings with the existing scoped forms. Each form preview showed live names during create and edit. Master-product edit still showed the persisted 123.45 catalog price, and service create/edit showed the decimal price and whole-minute duration. A local thumbnail uploaded from the store product form rendered in the draft preview and on the saved detail page. The offering link opened the Beta product with catalog fallback pricing. An Alpha reader with `store_product.read` and an explicit `product.read` deny opened the Alpha detail from its list. A missing offering showed an unavailable message and returned to Store Offered Products. The production build, lint, TypeScript and all 43 dashboard tests passed. The detail's sample seller, orders and reviews and a mobile browser pass were outside this run.

## Coupon management custom writes · 2026-12-19

Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes against isolated MySQL V24. Business Owner with read/create created a draft. Business Admin with read/update edited it, activated it, and paused it. Store Owner with read and explicit denies for create/update saw the paused coupon and had no write controls. Its explicit update deny overrode an allow. Store Manager with create alone saved a draft without a list fetch. Business Manager with update alone was blocked by the existing screen role gate and could update, activate and pause a known coupon through the scoped API. The run verified 14 HTTP 403 responses for denied actions and reads. A partial browser edit preserved the existing product target, and the backend rejected a percentage over 100. MySQL confirmed the paused edited coupon, both remaining drafts, and the retained product target. All 50 targeted backend tests, 43 dashboard tests, lint, TypeScript and production build passed.

## Promotion redemption accounting and cancellation · 2026-12-19

Backend `fb746e3` and dashboard `ba6cbdf` plus pending changes. Fresh isolated MySQL V24 included legacy V21 redemption fixtures before migration. V24 marked the old cancelled order's 20 discount reversed, retained the completed order's 10 discount active, and rebuilt its usage stats to count 1 and total 10. Existing discount amounts were preserved.

For a live FEFO checkout, the 10% coupon posted 157.50 and the automatic promotion posted 25, with count one each. The completed sale retained both entries. A second order posted 172.50 and 25, bringing counters to two and totals 330 and 50. Both configured coupon usage limits blocked a further checkout. A foreign-business cancellation was refused, then cancellation of the second order restored counts to one and amounts to 157.50 and 25. Duplicate cancellation and paid-order cancellation were rejected with counters intact. An accepted lower claim of 60 line discount and 10 bill discount posted precisely those amounts, then cancellation restored both. Chrome subsequently used the restored coupon, completed a 517.50 cash sale and downloaded a valid invoice. The final SQL ledger contained active coupon amounts 157.50 and 57.50, active cart amount 25, and reversed amounts 172.50, 25, 60 and 10. Usage totals were coupon 215 (two) and cart 25 (one). Preview-only requests did not consume redemption usage. All 59 targeted backend tests passed, including overlapping cart discount caps, lower claims and reversal. Concurrency stress and reconstruction of historically misattributed completed-order amounts remain outside this run.

## FEFO promotion preview and checkout totals · 2026-12-19

Dashboard `ba6cbdf` and backend `fb746e3` plus pending changes. Fresh isolated MySQL V23, with coupon creation/read granted only to the owner used for fixture setup. Ordinary Cashier accessed checkout preview with `order.create`. A 10% product-line coupon and an automatic 25 cart discount with a 1,000 minimum produced a 1,575 subtotal, 157.50 line discount, 25 bill discount and 1,392.50 payable for three units at the next FEFO price of 525. Automatic promotion alone returned 1,550. The cross-lot order saved the same values, reserved the correct quantities and completed with cash. With the first lot exhausted, preview rejected the submitted stale price as an authority and resolved 575, 1,725 subtotal, 172.50 line discount, 25 bill discount and 1,527.50 payable. A stale checkout claim returned 409 PRICE_CHANGED and left stock untouched. The fresh quote saved the exact amounts. The next unpriced lot used business price 499 and returned 449.10 for one unit, with the automatic promotion ineligible below its minimum. A second stale claim also returned 409 after a price decrease. Cancellation restored the 575 price. An invalid coupon was rejected, and supplied mismatched business/actor IDs did not change the scoped preview. Chrome displayed and saved the restored-price coupon payable of 517.50, resumed pending payment, recorded cash/change, completed the order and downloaded a valid invoice PDF.

All 51 targeted backend tests, 43 dashboard tests, lint, type-check and production build passed. Promotion-specific usage accounting remains open: the two saved orders produced coupon line discounts of 157.50 and 172.50 plus two 25 cart discounts, while the coupon usage API reported 190 from an equal split of the combined discounts. The cancelled order remained counted. The checkout discount totals and stock movements matched the calculated values. Preview and checkout did not alter stock for rejected stale claims.

## Catalog and checkout FEFO price consistency · 2026-12-19

Dashboard `ba6cbdf` and backend `fb746e3` plus pending changes. In the original isolated V23 run, Business A offering 1 resolved 888 from Business B's unrelated lot 1, although the actual Business A lot 2 price was 525. Product Details returned no price, and checkout saved 1,776 for two units. The direct foreign lot price request was denied, exposing the collision in the catalog and order lookup itself.

After the owner approved the next available FEFO lot price for the whole order line, a fresh V23 run verified the catalog list, store list, business list, scoped search and Product Details all returned 525 for the actual lot. A six-unit checkout reserved five units from lot 2 and one from the following lot, saved 3,150, and retained that price after cash completion and invoice generation. The five catalog reads advanced to 575 when the first lot was exhausted and to 499 when the next available lot was unpriced. Cancelling an order restored the 575 price. Business B offering 2, master 1 and lot 1 were distinct; both the offering-ID and legacy master-ID requests saved 888 and reserved the correct Business B lot. Chrome displayed 575 in POS, saved the same total, resumed a pending cash order, recorded cash/change, completed the sale and downloaded a valid invoice PDF.

Final verification: 64 targeted backend tests, dashboard lint, TypeScript, all 43 tests, and production build passed. Historical orders retained their saved price snapshots. Promotion preview against FEFO price changes and concurrent load stress remain open.

## Product Details pricing and custom grants · 2026-12-19

Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes against fresh isolated MySQL V23. The target lot ID differed from its store offering ID. Business Owner had pricing read/create and inventory create allowed, pricing update denied, created a selling price of 525 and followed Add Lot to the selected offering. Business Admin had read/update allowed and create and inventory create denied, replaced the price with 575. Store Manager had read allowed, create denied and update both allowed and denied, and saw the current price with no write actions. Assistant Manager had pricing read/create/update and inventory create denied and saw no lot-pricing column or pricing fetch. Nine direct denied API requests returned HTTP 403. Duplicate price creation, update against an unpriced lot and stale-version update were rejected. The current-price API returned the newly saved version immediately, and history and SQL confirmed the 525 version closed and 575 version current with type 2 on the actual lot. Fixed independent add/update semantics, type/identity payloads, and MySQL fractional-second validity comparisons. Nine backend tests, lint, type-check, all 43 dashboard tests and production build passed. Pricing permissions and history were verified for product lots, while checkout price precedence across differing offering/lot IDs and service pricing writes remain open.

## Manage Lots inventory reconciliation · 2026-12-19

Backend `fb746e3` and dashboard `ba6cbdf` plus pending changes. Maven compiled the backend and passed all 60 targeted unit tests (ProductLotServiceImpl, StoreInventoryServiceImpl and OrderServiceImpl). Chrome repeated the four custom grant combinations against a fresh isolated MySQL V23 schema, and all nine direct denied write requests still returned 403. Aggregate total and available stock were 7 before creation, 19 after creating a 12-unit lot, 22 after increasing its quantity to 15, 16 after reducing its quantity to 9, 16 after a metadata-only edit, and 7 after deletion. MySQL confirmed the retained comparison lot and audited IN +7, IN +12, ADJUST +3, ADJUST -6, ADJUST -9, with no extra transactions from metadata edits or denied writes.

A second fresh MySQL V23 run verified the cash-order API regression, including reservations, completion, cancellation, retry, invoice/PDF and cross-business denial. A reserved lot rejected deletion and an edit below the reserved quantity, and retained its stored counters during a metadata edit with stale input. A sold lot rejected deletion. Stock stayed at total 7, with blocked/sold changing from 2/0 to 0/2 on completion. Existing inventory discrepancies were not backfilled. A concurrency stress run and aggregate-only commands remain outside this verification.

## Manage Lots custom grants and writes · 2026-12-19

Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes on fresh isolated MySQL V23. Business Owner created a 12-unit lot with update/delete denied, Business Admin edited its code and unit price with create/delete denied, Store Manager deleted it with create/update denied, and Assistant Manager retained read access with all three write grants denied (including delete both allowed and denied). The live context matched each profile and all nine direct denied POST/PUT/DELETE requests returned HTTP 403. The dashboard hid unavailable controls and the direct offering link loaded the comparison lot after the write sequence. MySQL confirmed that the edited fixture was removed and the comparison lot remained. The form now omits blank expiry, normalizes date and offering ID values and preserves existing sold/blocked quantities. Lint, type-check, all 43 dashboard tests and production build passed. Inventory reconciliation failed: the aggregate total was 7 before and 19 after the sequence. Backend create adds stock, while manual update and delete persist lot changes without corresponding aggregate stock adjustments. Track the reconciliation under DEV-006 before accepting the complete inventory workflow.

## Store Details custom grants and writes · 2026-12-19

Chrome tested dashboard `ba6cbdf` and local backend `fb746e3` plus pending changes on fresh isolated MySQL V23. Business Owner cancelled an order with appointment updates denied. Business Admin completed one appointment and cancelled another with order updates denied. Assistant Manager retained both read permissions, had order updates denied and appointment updates both allowed and denied, and saw none of the three mutation controls. The live context matched the expected grants. SQL confirmed the three saved transitions and the unchanged comparison order and appointment. Lint, type-check, all 43 dashboard tests, and the production build passed. Direct denied API writes, actions that navigate to separate screens, and placeholder controls were outside this run.

## Stores custom grants and writes · 2026-12-19

Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes on fresh isolated MySQL V23. With All accessible stores selected, Business Owner created a store with update denied. Business Admin edited it with create disabled. Business Manager received a custom delete grant with create and update disabled, deleted the fixture, and confirmed its absence after navigation. Assistant Manager had delete both allowed and denied and all write controls were disabled. Store creation originally failed when the mapper converted the request's ID-only business reference. It now uses the authorized database entity. Store edits omit blank galleries. All nine StoreServiceImpl tests, lint, type-check, all 43 dashboard tests, and production build passed. Direct denied API writes and status toggling were outside this run.

## Manage Services custom grants and writes · 2026-12-19

Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes on isolated MySQL V23. Business Owner created a service with update denied. Business Admin edited it with create denied. Store Owner deleted it with create and update denied. The deleted service stayed absent after reopening the page. Assistant Manager had delete both allowed and denied, and all write controls were disabled. The first delete test found that the frontend only removed the row locally and the backend had no DELETE route. The rerun passed after the dashboard called the new route and excluded soft-deleted services. Backend Maven compile, dashboard lint, type-check, all 43 tests, and production build passed. Direct denied API requests and status toggling were outside the run.

## Manage Products custom grants and writes · 2026-12-19

Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes on isolated MySQL V23. Business Owner created a catalog product with update denied. Business Admin edited it with create denied. Store Owner deleted it with create and update denied. The product remained absent after reopening Manage Products because the dashboard now excludes the backend's soft-deleted status. Assistant Manager had delete explicitly allowed and denied, and all three write actions were disabled. Enabled controls matched effective grants for all four accounts. Status toggling and direct denied API writes were outside the run. Lint, type-check, 43 tests, and production build passed.

## Store Offered Services custom grants and writes · 2026-12-18

Headless Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes on isolated MySQL V23. Business Owner edited an Alpha offering with delete denied. Store Manager had create added and update denied, then created a Beta offering from the seeded service template. Business Admin had delete added and update denied, then deleted the same Beta offering and confirmed its absence after navigating back. Assistant Manager had update denied and delete both allowed and denied. Delete was excluded from the effective grants, all write controls were hidden, and the edited Alpha offering remained visible. Bulk deletion and direct denied API writes were outside the browser run.

## Store Offered Products custom grants and writes · 2026-12-18

Headless Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes on isolated MySQL V23. Business Owner edited an Alpha offering with delete denied. Store Manager had create added and update denied, then created a Beta offering. Business Admin had delete added and update denied, then deleted the same Beta offering and verified its absence after navigation. Assistant Manager had update denied and delete both allowed and denied. The effective grants excluded delete, the write controls were hidden, and the previously edited Alpha offering remained visible. Browser controls matched each account's live context grants. Bulk delete and backend rejection of direct denied writes were outside this run.

## Full role-by-screen regression · 2026-12-18

Headless Chrome reran dashboard `ba6cbdf` and backend `fb746e3` plus pending working-tree changes against a fresh isolated MySQL schema migrated through V23. All 35 seeded roles signed in and completed 26 route templates each. All 910 route guard outcomes matched the resolved permissions and active route rules. The dashboard rendered 258 screens and denied 652. No denied route had a visible sidebar link. There were no browser exceptions, session losses, missing renders or HTTP 5xx responses. The only HTTP errors were nine invoice lookups for an order without an invoice and one Customer 403 on a store-scoped order, which displayed the unavailable message. The run checked route entry, sidebar visibility and supporting reads using seeded grants and one fixture per detail route. Write actions and custom grant combinations were outside this run.

## Store offering create and edit regression · 2026-12-18

On dashboard `ba6cbdf` and backend `fb746e3` plus pending changes, Chrome opened both forms from Store Details, confirmed the Add form prefilled the destination and required a base item, edited a seeded offering in Store Alpha and created a new offering in Store Beta for both products and services. All four saves appeared in their respective lists against fresh isolated MySQL V23. The earlier edit failed because an empty string was sent to a JSON gallery column. The repaired forms omit empty galleries. Dashboard lint, type-check, all 43 tests and production build passed on the final frontend changes on December 15.

## Customer Order Details access · 2026-12-14

Headless Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes against isolated MySQL V23. Two orders shared a store. The original fixture had no customer, and the second linked to the customer record matching the Customer login email. Customer received 403 for both, while Business Owner saw both order details. A missing order and a denied order showed the same unavailable alert. Unavailable orders made no invoice requests, and Back to Orders preserved the Customer session. Six browser cases, dashboard lint, type-check, all 43 tests, and production build passed.

## Manage Services category permissions · 2026-12-14

Headless Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes on isolated MySQL V23. All seven permitted seeded roles selected the fixture category and saw the matching service. Assistant Manager sent no category directory request. The other six roles loaded the directory. No API failures or JavaScript exceptions occurred. Form opening and writes were outside the browser run. Lint, type-check, all 43 tests, and production build passed.

## User Role Permissions read access · 2026-12-14

Headless Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes on isolated MySQL V23. System Admin, Business Owner, and Store Owner opened the page and selected a role preview. Business Admin, Store Manager, and Assistant Manager had the sidebar link hidden and were denied before any directory requests. The Save control was absent in all six cases. No API failures or browser exceptions were observed. Lint, type-check, all 43 tests, and production build passed.

## Store Offered Services action permissions · 2026-12-14

Headless Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes on isolated MySQL V23. All seven permitted seeded roles matched expected Add, Edit, Delete, and selection visibility in table and grid views. The run checked the bulk Delete control after selection, opened available add/edit forms, and confirmed the base-service choice and request matched `service.read`. No API failures or browser exceptions were observed. The run did not submit writes. Dashboard lint, type-check, all 43 tests, and production build passed.

## Store Offered Services directory permissions · 2026-12-14

Headless Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes on isolated MySQL V23. All seven permitted roles selected the fixture business and store and loaded the seeded service. The four previously affected roles completed the workflow without requesting the business directory. The run recorded no failed API responses or browser exceptions. It did not open add/edit forms or submit writes. Dashboard lint, type-check, all 43 tests, and production build passed.

## Product Details route and lot permissions · 2026-12-13

Headless Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes on isolated MySQL V23. Nine roles opened the offering and viewed the seeded lot. Sales Associate, Cashier, and Customer Service Rep opened the offering without sending a lot request or seeing stock figures. Shift Supervisor and Customer were denied before sending an offering request. All 14 cases matched their grants and produced no failed API requests or JavaScript exceptions. Write actions and sample-data tabs were outside the run. Dashboard lint, type-check, all 43 tests, and production build passed.

## Employee Management directory permissions · 2026-12-13

Headless Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes on isolated MySQL V23. All eight permitted roles loaded the employee list, including the five with previous 403s. Role directory requests and the Add Employee role picker matched `user.permissions`. The five affected roles received filter options labeled by assigned role ID, and no role made the permissions directory request. All six enabled Add Employee forms opened. The run recorded no API failures or browser exceptions and did not submit writes. Dashboard lint, type-check, all 43 tests, and production build passed.

## Manage Lots directory permissions · 2026-12-13

Headless Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes against isolated MySQL V23. All eight permitted seeded roles selected the test offering and loaded its lot, including the five roles with previous 403s. Seven used the business and store pickers. Inventory Manager used direct product selection without a business or store directory request. Network traces matched directory and inventory grants and recorded no failed API responses or JavaScript exceptions. The browser check covered read access. Dashboard lint, type-check, all 43 tests, and production build passed.

## Store Details read permissions · 2026-12-13

Headless Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes on isolated MySQL V23. All 12 permitted seeded roles opened Store Details, including the six with earlier 403s. For each role, the test checked visibility and network requests for seven live tabs and the metrics panel, and opened every visible live tab. No API failures or browser exceptions occurred. Sample-data tabs and write actions were outside the run. Dashboard lint, type-check, 43 tests, and production build passed.

## Manage Products directory permissions · 2026-12-13

Headless Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending changes against isolated MySQL V23. All 14 permitted roles opened Manage Products, including the eight with earlier HTTP 403s. The permitted category and brand directory requests matched the role grants, and every role selected the seeded category and brand in the filters and retained the matching product. No failed API responses or browser exceptions were observed. The browser run covered entry and filtering. Dashboard lint, type-check, 43 tests, and production build passed.

## Store Offered Products action permissions · 2026-12-13

Headless Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending working-tree changes against isolated MySQL V23. All 12 permitted seeded role cases matched Add, Edit, Delete, and Manage Lots visibility in table and grid views. Every available add/edit form opened and its optional base-product selector and catalog request matched `product.read`. The first run expected an inactive role restriction on Manage Lots. The rerun applied the active permission-only route rule and passed all cases, with no failed API responses or browser exceptions. The run checked action visibility and form opening. It did not submit writes or navigate to Manage Lots. Lint, type-check, 43 tests, and production build passed.

## Store Offered Products permission regression · 2026-12-13

Headless Chrome tested dashboard `ba6cbdf` and backend `fb746e3` plus pending working-tree changes on isolated MySQL V23. All 12 permitted seeded roles displayed the test offering, including the nine whose previous entry checks recorded 403s. The browser trace confirmed that business directory and lot requests matched each account's corresponding read grant. No failed API responses or JavaScript exceptions were observed during entry. The browser run did not open row actions or submit the add/edit form. Dashboard lint, type-check, all 43 tests, and production build passed.

## Stores and POS permission regression · 2026-12-13

Headless Chrome ran against dashboard `ba6cbdf` and backend `fb746e3` plus pending working-tree changes, with isolated MySQL migrated through V23. The Stores list rendered named business groups and stores for all 12 permitted roles, including the nine that previously received 403 from `/api/business/list`. POS rendered for Sales Associate and Customer. Across the 14 observations there were no failed API responses or JavaScript exceptions. The POS rerun exercised page entry. Dashboard lint, type-check, all 43 tests, and production build passed.

## POS permission regression · 2026-12-13

Headless Chrome ran dashboard `ba6cbdf` plus the working-tree POS changes against backend `fb746e3` plus pending edits and isolated MySQL migrated through V23. The cashier's store product request succeeded. No store service or inventory request was sent during cashier POS entry, order placement, cash receipt, or order completion. The business owner's store product, service, and inventory requests returned HTTP 200. The owner generated and downloaded the cashier's invoice and the file passed PDF signature and end-marker checks. Dashboard lint, type-check, all 43 tests, and the production build passed. This browser rerun used Cashier and Business Owner accounts.

## Sidebar route access regression · 2026-12-13

On dashboard `ba6cbdf` plus pending changes with local backend and isolated MySQL V23, Chrome reran all 10 previously visible denied links for the seven affected roles. Each link was absent and direct navigation still showed a denial. Orders remained visible and rendered for all seven accounts. The route guards, sidebar, and dashboard shortcuts now use shared route permission and role configuration. Lint, type-check, all 43 tests, and the production build passed. Dependent API reads on permitted screens were outside this rerun.

## Order Details session regression · 2026-12-13

On dashboard `ba6cbdf` plus pending edits with isolated MySQL migrated through V23, Chrome reran Order Details and Profile for the 12 roles affected by the non-cash order regression. All 24 observations rendered, with no requests to the inactive payment-info route and no HTTP 401. Dashboard lint, type-check, 43 tests, and build passed. Order Details now reads the scoped order payment summary. Non-cash refunds fetch the order’s provider transactions only when requested by an authorized user. No provider refund was executed.

## Dashboard role-by-screen verification · 2026-12-13

Headless Chrome tested all 35 seeded roles on 26 active route templates, one screen at a time, against the local backend and isolated MySQL migrated through V23. Tested backend `fb746e3` and dashboard `ba6cbdf` plus pending working-tree edits. The run recorded 910 observations with no sign-in failures. 251 rendered, 647 showed a denial, and 12 allowed order-detail attempts lost the dashboard shell or reached sign-in after a 401 from the inactive payment-info path. Browser recovery allowed independent testing of each following screen. Ten denied cases exposed a sidebar link, and 59 rendered cases made at least one dependent request that returned HTTP 403. No HTTP 5xx responses were observed. Detail routes used one seeded fixture each. The run did not exercise each write action, custom permission override, or every workspace assignment.

## DEV-008 · Backend CI MySQL bootstrap · 2026-12-13

Updated the backend thorough workflow on `fb746e3` plus pending edits. It pipes the checked-in schema into the job MySQL service before Maven. Parsed the workflow YAML and tested shell command ordering, SQL input, and exit-code propagation with a Docker stub. A separate native MySQL 8 run applied the same baseline, migrated through V23, passed Hibernate validation, seeded the isolated workspaces, and confirmed a repeat bootstrap rejects a migrated schema. The actual Docker and hosted GitHub Actions job remain unverified.

## DEV-008 · Staging readiness assessment · 2026-12-13

Reviewed backend `fb746e3` and dashboard `ba6cbdf` plus pending release work in each checkout. Local clean bootstrap, V23 validation, and cash checkout with an authenticated browser PDF download passed in prior checks. The configured backend thorough CI job creates an empty MySQL database and skips the required core bootstrap before Spring invokes Flyway. The manual staging workflow requires an API URL plus login and tenant fixture settings. None of those settings were provided in the local environment. The default smoke checks login and order placement. It does not cover cash receipt, completion, inventory reconciliation, invoice download, or rollback. Paired hosted CI, a confirmed staging deployment and fixture, schema upgrade validation, and rollback evidence remain open. No staging requests or workflow dispatches were made.

## DEV-008 · Live browser cash checkout and invoice download · 2026-12-13

On the local dashboard and backend working trees, headless Chrome exercised a cashier cash order and a business owner invoice on isolated MySQL migrated through V23. POS placed a 525.00 order, showed underpayment feedback, left and resumed the pending receipt, recorded cash, showed 2.00 change, and completed the paid order. The owner generated and downloaded invoice-1.pdf. Chrome reported a completed 1,232-byte download and the disk file had a PDF signature and end marker. The store-scoped product list now reuses the existing pricing enrichment. Live fixtures verified the 499.00 business fallback and the 525.00 store override. All nine targeted backend tests and Maven packaging passed. Staging remains unverified.

## DEV-008 · Cash-first workflow on migrated MySQL · 2026-12-12

On backend `fb746e3` plus pending mappings and migrations, loaded the checked-in MySQL baseline into an empty isolated database, migrated through V23 and passed Hibernate schema validation. Authenticated live HTTP checks used a cashier, a business owner, and a different-business owner. A two-unit order totaled 998 and moved from blocked with cash pending to paid and completed. Underpayment and unpaid completion were denied. Receipt and completion retries preserved the payment and stock totals. Paid cancellation and invoicing before completion were denied. Lot and aggregate inventory showed two reserved, then zero reserved and two sold. Cancelling a second unpaid order released its reservation. Invoice generation after completion was idempotent, and the authenticated PDF response had the expected content type and PDF signature. Cross-business order and invoice reads were denied. All 16 targeted dashboard cash receipt and invoice tests passed. Live browser checkout, download handling, and staging remain pending.

## DEV-008 · Clean MySQL installation · 2026-12-12

On backend `fb746e3` plus pending customer mapping and V23 edits, imported the checked-in `ClappN/db/bootstrap/mysql8-core-schema.sql` into an empty, isolated MySQL 8 schema. The source contains 61 core table definitions and 14 initial sequence values. Flyway recorded baseline 1 and applied all 22 migrations through V23. Hibernate schema validation passed and the test workspaces seeded successfully. A second bootstrap attempt failed at the empty-schema guard and the 23 successful history entries remained intact. The run used the backend development profile with Hibernate validation enabled and did not import historical dump data.

## DEV-008 · Permission level migration · 2026-12-12

On backend `fb746e3` plus pending customer persistence edits and V23, a disposable MySQL schema loaded the legacy DDL and synthetic sequence values. Flyway recorded baseline 1 and applied all 22 migrations through V23. Hibernate schema validation passed and the backend seeded the overview test workspaces. SQL assertions confirmed a nullable VARCHAR(255) column, legacy -7 preserved as text, NULL preserved, and reapplying the SQL to an already-textual column preserved an existing text value. No existing permissions or assignments were rewritten. An entirely empty schema still requires the legacy bootstrap.

## DEV-008 · Customer decimal schema validation · 2026-12-12

On backend `fb746e3` plus the customer persistence edits, Maven packaging and all 13 customer service tests passed using the cached Byte Buddy agent. The updated regression assertion verifies exact storage arithmetic for 0.10 + 0.20. On isolated MySQL, the legacy schema-only baseline plus synthetic sequence rows migrated successfully through V22. Hibernate validation passed `customers.total_spent` and stopped at `permission.level` (INTEGER in MySQL, VARCHAR expected by the entity). Empty-schema Flyway bootstrap remains open.

## DEV-008 · MySQL baseline bootstrap investigation · 2026-12-12

On backend `fb746e3`, imported only 61 archived schema definitions from `ClappN/db/dump/Dump20260331` into disposable MySQL schemas, omitting dump data and Flyway history. Flyway recorded baseline 1 and applied all 21 migrations through V22. With Hibernate validation, startup failed on `customers.total_spent` because MySQL has DECIMAL(12,2) and the entity uses double. In a separate disposable schema, the same DDL plus synthetic sequence starting values allowed the dev profile to start with Hibernate update and seed the test workspaces. Empty-schema Flyway startup and production-style schema validation remain open.

## Dashboard overview live verification · 2026-12-12

Verified dashboard `ba6cbdf` plus pending shell and overview edits against backend `fb746e3`. Authenticated loopback API and headless Chrome checks used an isolated MySQL 8 instance and seeded test accounts. Owner counts (orders, employees, stores) matched the live API for store A1 (1, 36, 1), store A2 (2, 8, 1), business B (4, 2, 2), and store B1 (4, 2, 1). Cashier counts were (1, 0, 1). The backend denied the cashier employee request with HTTP 403. The owner saw Orders, Employees, Stores, POS, Invoices, and Customers. The cashier saw Orders, Stores, POS, and Customers. Promotions were absent for both seeded accounts. The cashier was assigned to one store.

Flyway failed to bootstrap a fresh schema at V3 because `business_product` did not exist. For runtime verification only, a separate disposable schema used Hibernate initialization with Flyway disabled. The process shut down the dedicated local services after verification.

## Dashboard overview live verification · 2026-12-11

Dashboard `ba6cbdf` plus pending UI edits and backend checkout `fb746e3`. The configured local backend had no listener on port 9090 and the production frontend URL uses an example host. No authenticated backend requests were made. Seven focused Vitest tests passed across overview, shell, and workspace scope, including a store-change loading reset and shortcuts filtered by destination role and permission. Real business and store counts and the live role matrix remain unverified.

## Responsive dashboard overview · 2026-12-11

On dashboard `ba6cbdf` plus pending shell and overview changes, lint passed with zero warnings, type-check passed, all 43 tests passed, and the production build passed. `FallbackDashboard.test.tsx` checks destination permission and role rules and loading reset on store change. Headless Chrome rendered the implemented overview with mocked workspace responses at 1440 px and 390 px and checked the metric grid and horizontal fit. Live backend workflows remain unverified.

## Responsive dashboard shell · 2026-12-11

On dashboard `ba6cbdf` plus pending shell edits, lint passed with zero errors and warnings, type-check passed, all 41 tests passed, and the production build passed. `src/components/shell/DashboardShell.test.tsx` verifies navigation coverage, role and permission filtering, active links, drawer dismissal, and logout. Headless Chrome checks at 1440 px and 500 px used a simulated signed-in cashier and verified the sidebar and drawer, visible workspace controls, and horizontal fit. Live authentication and backend workflows remain unverified.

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
Local rollout 2026-12-27 on 2cc33e8 and 4773dcc plus capability changes. Restored backup pre56-20261227-162320.sql matched V54 data hash. V55 and V56 successful. Another Clapp instance acquired 9090 before the attempted launch completed. Chrome 5174 verified store 1 POS off, business 151 off, 51 on, 52 inherited off and 51 on after return. Store settings GET denials recorded during switches. Test account and settings removed. Independent login preserved.
Dashboard 4773dcc plus features/capabilities/CapabilitySettings.tsx and its test. Wait for both workspace IDs to match before mounting settings. npm test passed 160 tests and typecheck passed. Chrome Kavya to Express all, Hitech, Banjara, Hitech and back to Kavya showed correct POS visibility with zero denied audit events. Test records removed.
2026-12-27 isolated V56 copy and verify84 build 2cc33e8 plus capability changes, dashboard 4773dcc plus workspace fix. All eight values tested through type 38, business 151, store 51, sibling 52 and unrelated 1, then reset through each level. Chrome direct POS, bookings, home visits, lots, packages and subscriptions blocked at 51 and links restored at 52. API 403 for orders/new, booking-details STORE and HOME separately, product-lots at store 1, store-offered-packages, store-subscriptions/packages and customer-app/pickup. Slots 30 minutes 200 and 31 minutes 400, over-limit staff booking 400. Test servers, copy and dump removed.
2026-12-27 isolated V56 verify84 build and dashboard Chrome 5174. SYSTEM_ADMIN saved type POS, BUSINESS_OWNER saved business POS, STORE_MANAGER and CASHIER direct /capabilities had no controls. API GET, PUT SET and INHERIT verified for type 38, business 151, store 51, sibling 52 and business 101. Only admin and owner recorded successful changes. Unauthorized writes and resets returned 403 and saved values remained intact. Temporary servers, database and dump removed.
Isolated V56 Chrome 5174 manager at store 51, separate admin API 9098. AuthProvider 10 second visible refresh. POS and bookings toggled off and on without reload. Disabled page replaced editor, links updated including Home Visits. One INR 200 Haircut restored and removed. New Booking did not reopen and customer search was blank when reopened. Orders 16 and bookings 11 unchanged, test environment removed.
Cleanup follow-up after transient MySQL outage. Reconnected and verified isolated cap90 held only the three named temporary users, 16 orders and the baseline 11 bookings. Stopped temporary server and dashboard, dropped cap90 and removed cap90.sql. Main database was not modified.
2026-12-28 PROFESSIONAL_PRICING on backend 270417f and dashboard 54987e0 with local pricing changes. Isolated Maven run passed 69 tests across CapabilityEngineTest, MeContextControllerTest, StaffAvailabilityServiceTest, BookingCompletionInvoiceServiceTest, CustomerAppServiceTest and OrderServiceImplTest after removing duplicate save stubbing. Embedded test covers hidden rates, blocked writes and deletes, store reactivation and sibling isolation. npm test passed 239 tests and typecheck passed. V66 was already applied. Restored the local backup to an isolated database. Created and completed bookings via API. Chrome showed the same Haircut draft switch from INR 200 to 375 and invoices 27 and 28 at INR 375 and 200. Both were issued while disabled. After fixing unlinked customer notifications, walk-in booking 31 generated invoice 29 for INR 375. Removed test servers and database.

## Delivery fees, areas and paid refunds

2026-12-29 · Store delivery fees, optional areas and paid cash refunds implemented on backend `794a4e5` and dashboard `96ed261`. V70 adds `store_delivery_rule` and `orders.delivery_fee`. The default fee is 0 and an empty area list keeps any address eligible. Checkout adds the saved fee after goods pricing. A paid cash delivery can be refunded before `OUT_FOR_DELIVERY`. Maven focused tests passed, including DeliveryRulesTest and the delivery refund case in OrderServiceImplTest. Dashboard `npm run typecheck` and `npm test` passed with 255 tests. Flyway applied V70 to local `clapp`. Backend 9090 reported UP. Browser sign-in was not completed, so the deliveries rules panel, customer fee display and staff refund confirmation were not exercised live.

## Paid add-on duration

2026-12-29 · Store-selectable add-on duration implemented on backend `a116e04` and dashboard `4a15f52`. `ADD_ON_EXTENDS_DURATION` defaults off, so customer bookings keep the parent duration and staff can lengthen the visit. Enabling it adds each selected add-on's service duration to slots, holds, staff lookup and the saved booking. Maven `-Dtest=CapabilityEngineTest,CustomerAppServiceTest` passed. Dashboard `npm run typecheck`, scoped ESLint and `npm test -- --run` passed with 254 tests. Schema `clapp` stayed up to date at V69 and backend 9090 restarted. Browser sign-in with the previously used local owner and admin accounts returned login failure, so the capabilities page and both booking flows were not exercised live.

## Service add-ons

2026-12-28 · Service add-ons verified on an isolated V67 restore with backend 55b45e8 and dashboard 2d1b2f2. Main backend and database remain on V66. Maven isolated build passed 65 tests including CapabilityEngineTest. Dashboard typecheck and 240 tests passed, followed by 24 focused tests after expanding CustomerShop coverage. Browser verified Scheduling, Haircut INR 200 plus Hair wash INR 75, live disable returning the quote to 200, invoice totals and linked order lines. API created and completed bookings. Cross-store and self pairs failed. Disabled writes and bookings returned 403. After repricing and disabling, invoice 22 retained 275. Re-enabling produced 295 on invoice 23. Removing the pairing preserved all invoices. Discarded the draft, logged out, stopped temporary servers and dropped the test database. Customer flow covered by component tests only.

## Package staffing

2026-12-28 · Package staffing verified on an isolated V68 restore at backend a82628b and dashboard c91c446. The main local database remains at V66. Isolated Maven test run passed 73 tests including BookingVisitServiceTest. Dashboard typecheck and 240 tests passed. The browser created a 60-minute subscription booking with Haircut and Hair wash assigned separately. Overlaps including a conflict only for the second employee were rejected. Chrome verified reassignment, unchanged staff after a rejected change and persistence after reload. API checks covered missing and invalid assignments, slot boundaries, both staff schedules, leave, partial shift, eligibility, cancellation, restored visits and blocked reactivation. A simultaneous single and package request produced one booking. Signed out, stopped test servers and removed the isolated database. Customer rescheduling was not manually exercised.

## Customer rebooking

2026-12-28 · Customer rebooking verified in Chrome on an isolated V68 restore at backend 4160ff5 and dashboard 6064e03. Isolated Maven run passed 74 tests including SchedulingAvailabilityTest. npm run typecheck and npm test passed with 246 dashboard tests. Chrome verified a new 45-minute paid appointment at INR 200 with only the free professional listed, a subscription booking with a different employee and three visits left, plus persistence after reload. The prior visits remained completed. The test plan referenced a temporary invoice. API checks covered active and expired holds, invalid dates and an occupied slot. Rebooking paid multi-service visits requires selecting one current service and any available add-ons. Package bookings use the original active seat and one eligible professional or store assignment. Logged out, stopped temporary servers and dropped the isolated database.

## Customer membership history

2026-12-29 · Customer membership history verified on isolated V68 with backend 96ffea1 and dashboard bcd1f82. 77 focused backend tests and 250 dashboard tests passed. Signed in through localhost and checked 1 used, 1 reserved and 3 available of 5, unlimited usage, 4 unused from the previous term, one combined visit for two services, cancellation restoration, both filters and reload. Signed out, stopped test servers and confirmed removal of the isolated database.

## Completed visit feedback

2026-12-29 · Customer visit feedback verified on isolated V69 with backend 6a6896c and dashboard 1155ee8. Maven test on an isolated source copy passed 78 focused tests including CustomerAppServiceTest. npm run typecheck and npm test -- --run passed with 252 tests including VisitFeedbackForm.test.tsx. Signed in through localhost and edited Saree Pico from four to five stars with a comment. Rated Alterations three without a comment. Confirmed both on reload, no controls for cancelled or placed bookings, exactly two rows, logout and removal of the isolated database.

## Local V69 integrated verification

2026-12-29 · Main local Clapp upgraded to V69 at backend 6a6896c and dashboard 1155ee8. Backend 9090 and dashboard 5173 running. Customer package rebooking shortened a 60-minute visit to 30 minutes. Customer selection allowed a disabled employee whom package staff validation rejected.

Restored the pre-upgrade mysqldump into a temporary schema with 120 tables and V66. Verified the retained backup checksum. Started the source-matched verify98 build with dev seeding disabled. Flyway applied V67, V68 and V69 successfully. Used a second Vite origin on 5174 against the same main backend to preserve the existing admin session.

Browser checks with a temporary salon and customer confirmed a 200 INR haircut plus a 75 INR wash quoted 275 INR and stored the 75 INR extra. A separate subscription rebooking reserved both benefits, reducing each available balance from four to three. Two active stylists were assigned independently for the same appointment and persisted after staff reload and customer login. The original visit retained its five-star comment. Both cancellations succeeded and restored package availability to four per service. Membership history showed purchase, renewal, usage and restoration.

CustomerAppService.book uses SLOT_MINUTES for subscription bookings and RebookVisit.tsx sets 30 minutes. The paid add-on also used only the parent duration. Confirm add-on time policy. Customer booking accepted an employee with an active membership and disabled login. Package reassignment refused until that test login was enabled.

Removed temporary business data, accounts, sessions, notifications, bookings, ratings and subscriptions. Compared all pre-existing table counts to the restore. Only 18 audit events and three Flyway rows were added. New feedback and add-on tables were empty. Dropped restore copy and stopped 5174. No application source changes. Excluded existing logs and preview files.

## Package window regression

2026-12-29 · Package rebooking and disabled employee fixes verified on an isolated V69 copy at backend d3e3037 and dashboard 2c4e85b. Main backend 9090 restarted and dashboard 5173 responding. No migration required.

Isolated Maven test run passed 79 focused tests including CustomerAppServiceTest. npm run typecheck and npm test -- --run passed 252 dashboard tests including CustomerShop.test.tsx. Chrome verified both a repeated and a fresh two-service appointment at 17:00 for 60 minutes. Only Stylist One appeared while Stylist Two was disabled. A 17:00 reservation moved the last available start to 16:00. Reload retained 60 minutes. Cancellation restored both benefits and the 17:00 slot. API rejected direct disabled employee and closing overrun requests with 400. Dropped the temporary copy, stopped temporary ports and confirmed main HTTP responses 401 for unauthenticated customer home and 200 for dashboard.
