# Handover

## Current checkpoint · 2026-12-31

Root `d9c989e`, backend `38de8b1`, dashboard `7ff0040`, design 1 `fb065a2`, design 2 `e9ab167` and website 3 `9cc7906`. Local `clapp` is PostgreSQL 16 at Flyway V3, listening on 5432. `start-postgres.ps1` at the workspace root starts the portable server under `ClappN/.local-private` when it is not already running, and leaves it alone when database `clapp` already answers. Backend 9090 was not started in this pass.

## In progress · 2026-12-30

Draft master catalogs for all 129 live business types are in `docs/master-catalog/`. They reuse the earlier Kavya Ladies Corner products and boutique services, the Express Saloons salon services, and the Hair Care Combo package. Gathered products and services fill each type to at least 60 items. `validate.py` passed on 129 type files. Nothing was imported into the fresh PostgreSQL database. Review is still open. Do not push.

## Current checkpoint · 2026-12-30

Root `d9c989e`, backend `38de8b1`, dashboard `7ff0040`, design 1 `fb065a2`, design 2 `e9ab167` and website 3 `9cc7906`. Local `clapp` is PostgreSQL at Flyway V3. Backend 9090 is UP. Dashboard 5173 is serving Vite.

Kavya Ladies Corner now has store **Kavya** with 77 boutique products, 6 boutique services, 78 lots and Hair Care Combo at ₹220. Express Saloons has **Express Saloon @ Hitech City** and **Express Saloon @ Banjara Hills**, each with the 54 live salon services. Kavya owner POS sold Hair Rubber Bands for ₹25 cash on orders `#1` and `#2`, both Completed. Kavya booking `#1` is Alterations for 2026-12-31 10:00. Express bookings `#2` and `#3` are Haircut at ₹200. Express POS stays off because those stores offer services only. Haircut can be booked on both branches. Acne treatment facial is priced at ₹300 on Banjara Hills only. The other Express services still need selling prices, minimum cost and MRP before they can be booked. Ladies' Accessories has a catalog amount and no restored lot. The Express owner session was left on `/bookings` for Banjara Hills. See [store and catalog checks](TESTING.md#latest-kavya-and-express-saloons-store-catalog-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-30

Root `d9c989e`, backend `38de8b1`, dashboard `7ff0040`, design 1 `fb065a2`, design 2 `e9ab167` and website 3 `9cc7906`. Local `clapp` is PostgreSQL at Flyway V3. Backend 9090 is UP. Dashboard 5173 is serving Vite.

Public signup created **Kavya Ladies Corner** for `kavya@clapp.com` and **Express Saloons** for `shishira@clapp.com`. Both owners signed in as `BUSINESS_OWNER` with no stores yet. System Admin `/businesses` listed both businesses as Active, each with 1 employee and 0 stores. Stores, catalog, lots and a POS sale are still open. Local account-created mail was logged. See [business signup checks](TESTING.md#latest-kavya-and-express-saloons-signup-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-30

Root `da48bc8`, backend `9660cc3`, dashboard `54f0688`, design 1 `fb065a2`, design 2 `e9ab167` and website 3 `9cc7906`. Local `clapp` is PostgreSQL at Flyway V3. Backend 9090 is UP. Dashboard 5173 is serving Vite. Design 1 5174, design 2 5176 and website 3 5177 are serving Vite.

Local development now uses PostgreSQL. The previous MySQL database was backed up first. The fresh database keeps configuration seed data: 129 business types, 266 categories, 280 brands, 37 roles, 207 permissions, 715 role-permission grants, country, currency, platform GST defaults and public site settings. Businesses, stores, products, customers, orders, invoices and other operational tenant rows were not imported. One local System Admin remains so the dashboard can sign in. `/business-types`, `/categories`, the product brand filter, `/privileges`, `/user-role-permissions`, `/gst-settings`, `/public-site` and `/capabilities` loaded. Empty tenant screens stayed empty. Website 3 create-account still loaded public business types. A throwaway business type was created and then removed. Later the same day the local stack was restarted. Health stayed UP, seed counts were unchanged, `/home` still showed 0 stores, and `/pos` asked for an active store. A POS sale was not re-run because no store catalog is present. See [PostgreSQL development cutover checks](TESTING.md#latest-postgresql-development-cutover-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-30

Root `f8d9a54`, backend `78a4e4f`, dashboard `54f0688`, design 1 `fb065a2`, design 2 `e9ab167` and website 3 `9cc7906`. Local `clapp` is at V77. Backend 9090 is UP. Dashboard 5173 is serving Vite. Design 1 5174, design 2 5176 and website 3 5177 are serving Vite.

POS checkout still defaults to Cash. When `CREDIT` is enabled, a saved customer can be sold on credit. Guest checkout cannot. Recording credit marks the order paid, keeps the unpaid amount on the customer ledger, and lets the sale complete and invoice. Customer detail shows the outstanding balance, recent credit entries and a repayment form. The customer list shows a credit amount only while a balance remains. Customer statements stay partial because there is no printable statement. Cashier credit sales used throwaway customer Credit Check 20261230. Order `#68` was repaid in parts, and order `#69` was repaid in full. Both sales completed. The receipt for order `#69` loaded after credit was recorded. Outstanding on that customer is ₹0.00. `/capabilities` showed Customer credit inheriting Enabled. At 390px Cash stayed selected and Credit stayed blocked for a guest.

See [POS customer credit checks](TESTING.md#latest-pos-customer-credit-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-30

Root `07075b1`, backend `1d55253`, dashboard `78a9974`, design 1 `fb065a2`, design 2 `e9ab167` and website 3 `9cc7906`. Local `clapp` is at V76. Backend 9090 is UP. Dashboard 5173 is serving Vite. Design 1 5174, design 2 5176 and website 3 5177 are serving Vite.

Website 3 lives in `websites/3`. It shows regular or detailed content and four themes: Harbor, Linen, Ink and Grove. Clapp admin chooses the published theme, content mode, and whether visitors may switch those options on `/public-site`. Admin published Grove with regular content, website 3 followed that choice, then admin locked visitor switching and website 3 hid the switchers. Defaults were restored to Harbor, detailed content, and visitor switching on. Create account still loaded public business types. A new signup was not created in this pass. Official social URLs were not added.

See [website 3 checks](TESTING.md#latest-website-3-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-30

Root `30077b7`, backend `112bd79`, dashboard `781be70`, design 1 `fb065a2` and design 2 `e9ab167`. Local `clapp` is at V75. Backend 9090 is UP. Dashboard 5173 is serving Vite. Design 1 5174 and design 2 5176 are serving Vite.

The earlier public Clapp site moved to `websites/1` as design 1 and kept the dark glassy look on port 5174. Design 2 is a separate React site in `websites/2` with a light paper and terracotta theme on port 5176. Both sites show business benefits, Launch as Open now, Studio and Multi-store as Talk to us, guides, promotions and social placeholders. Design 2 create-account loaded public business types, created Site Design2 Studio, reset the form, and logged the account-created email. A second signup with the same email was rejected. The new owner signed in with business id 203 and no stores. Official social URLs were not added.

See [public site design checks](TESTING.md#latest-public-site-design-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-30

Root `c6022e2`, backend `112bd79`, dashboard `781be70` and public site `cfbc6c8`. Local `clapp` is at V75. Backend 9090 is UP. Dashboard 5173 is serving Vite. Public site 5174 is serving Vite.

The public Clapp site is a separate website on port 5174. Home now leads with sell, book and run the store from one account, and the sample preview switches among bookings, cash POS, stock and stores. Benefits, pricing, guides, promotions, social and create-account state what the business gets. Pricing still showed Launch as Open now and Studio and Multi-store as Talk to us. The FAQ opened the answer for what happens after signup. At 390px the header stayed usable. A new signup was not created in this pass. Official social URLs were not added.

See [public site benefit redesign checks](TESTING.md#latest-public-site-benefit-redesign-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-30

Root `3b950db`, backend `112bd79`, dashboard `781be70` and public site `e9cc289`. Local `clapp` is at V75. Backend 9090 is UP. Dashboard 5173 is serving Vite. Public site 5174 is serving Vite.

The public Clapp site is a separate website on port 5174. Home, features, pricing, guides, promotions, social and create-account loaded. Pricing showed Launch as Open now and Studio and Multi-store as Talk to us. Share links used the page URL. `/social` said the official Facebook, Instagram and YouTube page links are not added yet. Create account created Site Reset Studio, reset the form, and logged the account-created email. A second signup with the same email was rejected. The new owner signed in as Business owner with no stores yet. Site Check Studio from the earlier signup remained. Official social URLs were not added. Inbox delivery was not attempted.

See [public site checks](TESTING.md#latest-public-site-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-30

Root `9c90973`, backend `801a75d` and dashboard `781be70`. Local `clapp` is at V75. Backend 9090 is UP. Dashboard 5173 is serving Vite.

Account created, invite, password-reset, account activate or deactivate, and staff-access emails are sent in local log mail. Register of a throwaway account logged the account-created email. A new Express Saloons cashier received an invite, and first login required a new password before other access. User management, employee management and store Personnel on `/store/51` sent reset emails. Completing a reset signed the throwaway account back in with the new password. Disable and enable sent the account status emails. Employee deactivate and activate sent the staff-access emails. The throwaway cashier was left inactive. Kavya staff were not changed. A new business-owner account email was not created in this live pass. Dark theme was left on `/store/51`.

See [account email checks](TESTING.md#latest-account-email-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-30

Root `bd7c1c0`, backend `f67685f` and dashboard `5e48af8`. Local `clapp` is at V74. Backend 9090 is UP. Dashboard 5173 is serving Vite.

Customer shop and signed-in dashboard bodies now stay within the header width. Customer Ramu checked `/customer/products`, `/customer/services` and `/customer/home` in dark and light theme. At 1887px, 2200px, 1440px and 390px the body stayed inside the header. Grid and list both stayed inside. System Admin checked `/businesses` and `/orders`. At 2200px both bodies matched the header. At 1920px and 390px they stayed inside. Express Saloons cards stayed inside the Express header. The cart stayed empty. Dark theme was left on `/businesses`.

See [header width checks](TESTING.md#latest-header-width-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `fd800f9`, backend `f67685f` and dashboard `04687e6`. Local `clapp` is at V74. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

Dark theme tiles now use `#1b24219e` on the dashboard, permission groups, Express Saloons location cards, and the customer catalog. Business Directory tiles, User Role Permissions groups, Express Saloons cards, and customer Products and Services tiles used that fill, and names and prices stayed readable. Search fields and the Edit Business dialog stayed solid. Light theme Express Saloons cards stayed cream. The Edit Business dialog was cancelled without a save. Dark theme was left on `/businesses`.

See [dark theme tile checks](TESTING.md#latest-dark-theme-tile-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `6988a13`, backend `f67685f` and dashboard `d674b9e`. Local `clapp` is at V74. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

`/user-role-permissions` and `/privileges` now show readable role names, permission titles and allowed counts. System Admin opened both pages. Kavya showed `87 of 207 permissions allowed · Business Owner`, and Cashier showed 14. Search for `view store` listed View store, View store metrics, View store product and View store service. User Role Permissions stayed preview-only. No permission checkbox was changed, and Business Owner stayed at 87 and Cashier at 14. Dark theme was left on `/user-role-permissions`.

See [permission page checks](TESTING.md#latest-permission-page-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `9fd0ccf`, backend `f67685f` and dashboard `5099c65`. Local `clapp` is at V74. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

Dark theme gray and white-gray backgrounds now use `#31403b52`. Kavya owner checked `/store/1` and `/store-offered-products`. Sales activity cards, the product table header and the Back to Stores button used that translucent fill, and names and prices stayed readable. The product search field stayed solid. Light theme table headers stayed light gray. Dark theme was left on `/store-offered-products`.

See [translucent dark gray background checks](TESTING.md#latest-translucent-dark-gray-background-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `d2d8e14`, backend `f67685f` and dashboard `7586d53`. Local `clapp` is at V74. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

Store page order lists now show the latest order first. Kavya owner opened `/store/1`. Overview Recent Activity listed Order `#67`, `#66`, `#65` and `#64`. The Orders tab started at `#67`, and the Sales list started at Order `#67` and ended at Order `#1`. Dark theme was left on `/store/1`.

See [store page order list checks](TESTING.md#latest-store-page-order-list-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `b593b79`, backend `f67685f` and dashboard `b866140`. Local `clapp` is at V74. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

Dark dashboard tiles and cards use a translucent fill. Kavya owner checked `/businesses` and `/store-offered-services`. Names, counts and prices stayed readable. Search fields and the Edit Business dialog stayed solid. Light theme tiles stayed cream. Edit was cancelled without a save. Dark theme was left on `/businesses`.

See [translucent tile checks](TESTING.md#latest-translucent-tile-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `3b21487`, backend `f67685f` and dashboard `7d70915`. Local `clapp` is at V74. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

The dashboard header and the Craftline sidebar bar are the same height and the same sidebar color. A vertical line separates the sidebar from the header and the page. Kavya owner checked `/businesses` and `/store-offered-services` in light and dark theme. Both bars were 64px and met on the same bottom edge. Dark theme was left on `/businesses`.

See [header and Craftline bar checks](TESTING.md#latest-header-and-craftline-bar-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `c23c0d5`, backend `f67685f` and dashboard `584d8d9`. Local `clapp` is at V74. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

Dark theme horizontal lines and list dividers are semi-transparent. Kavya owner checked `/businesses`, `/stores`, `/customers` and `/orders`. The previous light gray rules were gone, and search fields kept a visible border. Light theme dividers stayed unchanged. Dark theme was left on `/businesses`.

See [dark theme divider checks](TESTING.md#latest-dark-theme-divider-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `fefca2d`, backend `f67685f` and dashboard `78cbcee`. Local `clapp` is at V74. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

The `/businesses` list shows contact, operating hours and address. Description stays hidden until the info icon beside the business name is opened. Kavya owner opened the icon on the tile and on the wide table, and the description stayed off the list otherwise. Search for `Beauty` still found Kavya. Dark theme was left on `/businesses`.

See [business list description checks](TESTING.md#latest-business-list-description-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `423b14b`, backend `f67685f` and dashboard `91e79bd`. Local `clapp` is at V74. Backend 9090 was restarted on the current source. Dashboard 5173 is serving Vite.

Catalog search now matches every typed word. Products, services, packages and subscription packages can store optional search names for other spellings or languages. Those names stay off the selling name. Customer search suggests matching names after two characters. POS search also uses SKU, catalog names, search names, categories, brands and package item names. Hair Rubber Bands was used for a temporary Hindi search name and then restored to no search names. The POS cart stayed empty. The Kavya owner session was left on Express Saloons.

See [catalog search checks](TESTING.md#latest-catalog-search-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `bcf47b7`, backend `207c333` and dashboard `1c3b52e`. Local `clapp` is at V73. Backend 9090 was restarted on the current source. Dashboard 5173 is serving Vite.

A store can enable or disable prescription upload. The switch stays off until a store turns it on. When it is enabled, POS checkout, customer pickup, customer delivery and the cart show an optional prescription ID and an optional image or PDF. Both stay optional. The order keeps those values, and order detail shows them for dispensing. When the switch is off, checkout rejects prescription details. Kavya was used for the check and then returned to Inherit, so prescription upload is off there again. Orders `#64`, `#65` and `#66` from that check are cancelled. The customer cart was left empty, and the customer session was left on `/customer/cart`.

See [prescription upload checks](TESTING.md#latest-prescription-upload-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `f2fea8b`, backend `9475dce` and dashboard `6d6ed3d`. Local `clapp` is at V72. Backend 9090 was restarted on the current source. Dashboard 5173 is serving Vite.

Store create now requires the store location, area, city, state and country. Latitude and longitude stay optional. The form asks whether the store offers products, services and packages. Products require point of sale, services require bookings, and packages require package sales. Pickup, delivery, lots, home visits, add-ons, professional pricing, subscriptions and booking duration can stay on Configure later. Offerings the store does not sell are turned off for that store. System Admin created **Setup Check Store** under Kavya with those fields, reopened it, and deleted it. The store list returned to 4 stores. Existing Kavya still opens for edit and asks for the new location fields before Update.

See [store location and offering checks](TESTING.md#latest-store-location-and-offering-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `08a2abd`, backend `0d6f2e4` and dashboard `8ae3c10`. Local `clapp` is at V71. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

Dark theme now keeps names, prices, statuses and actions readable on the login page, customer shop, Express Saloons and signed-in dashboard. Notifications, employee initials, lot filter chips, catalog filter panels and catalog prices stay visible. Login asks for the account email. The stored theme stays applied, and the Light/Dark control matches it. The salon owner session and dark theme were left on `/bookings`. The customer cart was left empty.

See [dark theme checks](TESTING.md#latest-dark-theme-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `1d96ec0`, backend `0d6f2e4` and dashboard `4add668`. Local `clapp` is at V71. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

Customer Products and Services list view now shows two cards per row on screens 1120px and wider. At 1189px, product and service list cards stayed readable, and an expanded pickup or booking form spanned the list width. At 1119px and 800px the list stayed one column. The cart was left empty.

See [customer catalog list layout checks](TESTING.md#latest-customer-catalog-list-layout-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `006f29e`, backend `0d6f2e4` and dashboard `80ece61`. Local `clapp` is at V71. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

Customer catalog filters now stay aligned under the header while the catalog scrolls. The empty band above **FILTERS** is gone in grid, list and services. Clicking **Hair Accessories** after scrolling still returned 17 results. The cart was left empty.

See [customer catalog scroll checks](TESTING.md#latest-customer-catalog-scroll-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `7d1550b`, backend `0d6f2e4` and dashboard `cc5e204`. Local `clapp` is at V71. Backend 9090 was restarted on the current source. Dashboard 5173 is serving Vite.

Customer catalog offers now include MRP. Product and service tiles show the store name, brand, discount, seller rating, price and MRP. Category and master-product labels stay off the customer product display. **Hair Rubber Bands** showed **37.5% off**, and the Face Wash detail page showed **Himalaya**, **33.6% off** and **MRP ₹149.00**. Typecheck, scoped lint and 264 dashboard tests passed. The cart was left empty.

See [customer discount and product label checks](TESTING.md#latest-customer-discount-and-product-label-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `00d2472`, backend `fad6156` and dashboard `9a8a7a7`. Local `clapp` is at V71. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

Category and brand highlights are small clickable colored text with no pill border. Clicking **Hair Accessories** filtered the catalog to 17 results, and clicking **Himalaya** left the one Himalaya product. Typecheck, scoped lint and 263 dashboard tests passed.

See [category and brand highlight checks](TESTING.md#latest-category-and-brand-highlight-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `da27105`, backend `fad6156` and dashboard `6418556`. Local `clapp` is at V71. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

Customer catalog tiles have a box shadow. Products, Services, Wishlist and seller catalogs switch between grid and list. A large screen started in grid, and 800px and 390px started in list. Typecheck, scoped lint and 262 dashboard tests passed. The cart was left empty.

See [customer catalog layout checks](TESTING.md#latest-customer-catalog-layout-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `21d6d00`, backend `fad6156` and dashboard `c25ef52`. Local `clapp` is at V71. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

Customer catalog tiles are smaller. `/customer/products` showed 6 columns with **Add to cart** and **Order for pickup** still readable. Cart add, quantity, remove and reload all worked, and the cart was left empty. Typecheck, scoped lint and 261 dashboard tests passed.

See [customer tile and cart checks](TESTING.md#latest-customer-tile-and-cart-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `137597b`, backend `fad6156` and dashboard `6a9fce9`. Local `clapp` is at V71. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

## Previous checkpoint · 2026-12-29

Root `412f294`, backend `fad6156` and dashboard `db32a59`. Local `clapp` is at V71. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

## Previous checkpoint · 2026-12-29

Root `81c55d0`, backend `fad6156` and dashboard `3eb6262`. Local `clapp` is at V71. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

Remaining signed-in pages now use the shared page header, cream tiles and shell theme control. Business directory and business detail show the store type name. Store and business detail titles no longer fall back to Craftline. Dark mode keeps prices and labels readable. The stored session user no longer keeps a password field. Typecheck, scoped lint and 259 dashboard tests passed.

See [unique style checks](TESTING.md#latest-unique-style-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `74e6649`, backend `fad6156` and dashboard `a631937`. Local `clapp` is at V71. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

POS checkout now uses the shared page header, content width and cream product tiles. Product names, prices, MRP and discounts stay readable. System Admin added Hair Rubber Bands, changed quantity, searched Bobby Pins, saved and resumed a draft, opened payment with cash still selected, and opened Drafts and Orders. Typecheck, scoped lint and 259 dashboard tests passed.

See [unique style checks](TESTING.md#latest-unique-style-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `e765891`, backend `fad6156` and dashboard `e2a07f1`. Local `clapp` is at V71. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

The dashboard, login, customer shop and Express Saloons share one compact visual system. Signed-in System Admin pages now use one content column: the same left edge and the same width on home, profile, GST, capabilities, orders, order details, lots, categories, users, products, POS, store and product detail. Dark mode keeps the dark paper and surface colors. A signed-in visit to `/login` returns to `/home`. Profile shows the account email. Typecheck, scoped lint and 259 dashboard tests passed.

See [unique style checks](TESTING.md#latest-unique-style-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `c817d9f`, backend `fad6156` and dashboard `8cc631f`. Local `clapp` is at V71. Backend 9090 stayed UP. Dashboard 5173 is serving Vite.

The dashboard, login, customer shop and Express Saloons now share one compact visual system: IBM Plex Sans, one type scale, one tile border and radius, and the teal brand color. Typecheck, scoped lint and 259 dashboard tests passed. Login showed the compact 15px heading, cream tiles and teal Sign in button on desktop and a 390px viewport. Express Saloons used the same font, tiles and compact headings. `/orders` redirected to sign-in, so a signed-in style check remains open.

See [unique style checks](TESTING.md#latest-unique-style-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `757af20`, backend `fad6156` and dashboard `b9e7b63`. Local `clapp` is at V71. Backend 9090 was restarted on the current source. Dashboard 5173 is serving Vite.

Dashboard lists reuse highlight chips, name links and back links. Store, business and currency names replace visible IDs. Customers, invoices, packages and promotions gained extra filters, and offering filters autofill from the workspace. Product order history now includes the billed customer name. Typecheck, scoped lint and 259 dashboard tests passed. Express Saloons still reported the branch catalog unavailable. `/orders`, `/customers` and `/store-offered-products` redirected to sign-in, so a signed-in name and filter check remains open.

See [name, highlight and filter checks](TESTING.md#latest-name-highlight-filter-and-link-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `8662d2d`, backend `0752166` and dashboard `901ed97`. Local `clapp` is at V71. Backend 9090 was restarted on the current source. Dashboard 5173 is serving Vite.

Remaining list screens page through the shared pager. The pager stays visible, sticks to the bottom of a reserved list frame, and returns to page 1 when filters change. Headers and filters stay in place while the body scrolls. Typecheck, scoped lint and 258 dashboard tests passed. Express Saloons kept the pager in place on an empty catalog. `/orders` redirected to sign-in, so a signed-in page-change check remains open.

See [pagination checks](TESTING.md#latest-pagination-and-stable-list-layout-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Previous checkpoint · 2026-12-29

Root `bb9b1da`, backend `0752166` and dashboard `febef08`. Local `clapp` is at V71. Backend 9090 was restarted on the current source. Dashboard 5173 is serving Vite.

List screens page client-side collections with a shared pager that stays visible, keeps a minimum list height, and returns to page 1 when filters change. Typecheck, scoped lint and 257 dashboard tests passed. `/orders` redirected to sign-in, so a signed-in page-change check remains open.

See [pagination checks](TESTING.md#latest-pagination-and-stable-list-layout-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Earlier checkpoint · 2026-12-29

Root `129ea9d`, backend `0752166` and dashboard `e098b4b`. Local `clapp` is at V71. Backend 9090 was restarted on the current source. Dashboard 5173 is serving Vite.

The dashboard sidebar and top header stay fixed. Page content scrolls in `#dashboard-content`. The customer shop header stays fixed and `.market-main` scrolls. Page titles use compact type, and each page keeps its own layout. Typecheck, scoped lint and 256 dashboard tests passed. Login showed the compact sign-in heading. A signed-in browser check of body scrolling remains open because `/home` redirected to sign-in.

See [layout checks](TESTING.md#latest-layout-and-scroll-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Earlier checkpoint · 2026-12-29

Root `1d132f6`, backend `0752166` and dashboard `8dab129`. Local `clapp` is at V71.

Product catalog and Service catalog stay in the System Admin menu. Business and store users open those catalog pages from Store Offered Products and Store Offered Services. Offering create still reads the catalog. See [catalog menu checks](TESTING.md#latest-catalog-menu-checks).

## Earlier checkpoint · 2026-12-29

Root `4cabf04`, backend `0752166` and dashboard `8cd5b53`. Local `clapp` is at V71.

Store product and service create copies the catalog amount onto the offering unless the store enters another price. Checkout uses a priced FEFO lot first, then that stored offering price. Offerings with no lots sell without inventory. V71 backfills missing offering prices from the catalog amount. See [store offering sale price checks](TESTING.md#latest-store-offering-sale-price-checks).

## Earlier checkpoint · 2026-12-29

Root `e65f04a`, backend `794a4e5` and dashboard `96ed261`. Local `clapp` was at V70. Each store can set a delivery fee and optional delivery areas. Checkout adds the fee after goods pricing. Staff can refund a fully paid cash delivery before it goes out. The default fee stays 0 and an empty area list keeps delivery open. See [delivery fee checks](TESTING.md#latest-delivery-fee-checks).

## Previous checkpoint · 2026-12-29

Root `7915d12`, backend `a116e04` and dashboard `4a15f52`. Local `clapp` was at V69. Each store chose whether paid add-ons extend the visit or keep the parent duration while staff can lengthen it. See [paid add-on duration checks](TESTING.md#latest-paid-add-on-duration-checks).

Earlier notes below that say the main database remains at V66 were written before the local V69 upgrade. Logs and pricing preview files stay out of commits.

See [package window checks](TESTING.md#latest-package-window-checks), [visit feedback](TESTING.md#latest-visit-feedback-checks) and [NEXT_PLAN.md](NEXT_PLAN.md).

## Earlier checkpoints · 2026-12-28 and 2026-12-29

2026-12-29 · Package rebooking and disabled employee fixes verified on an isolated V69 copy at backend d3e3037 and dashboard 2c4e85b. Main backend 9090 restarted and dashboard 5173 responding. No migration required. Removed the test database and temporary servers. Paid add-ons retain parent duration pending a timing decision. Logs and pricing previews left out of commits.

2026-12-29 · Main local Clapp upgraded to V69 at backend 6a6896c and dashboard 1155ee8. Backend 9090 and dashboard 5173 running. Backup restored before upgrade. Test data removed and audit history preserved. Customer package rebooking shortened a 60-minute visit to 30 minutes. Customer selection allowed a disabled employee whom package staff validation rejected. See TESTING.md.

2026-12-29 · Customer visit feedback verified on isolated V69 with backend 6a6896c and dashboard 1155ee8. Removed the isolated database and servers. Main remains V66. Back up and apply V67 through V69 before running this build locally. Existing logs and pricing previews excluded.

2026-12-29 · Customer membership history verified on isolated V68 with backend 96ffea1 and dashboard bcd1f82. Removed the test servers and database. Main database remains at V66. Apply V67 and V68 before running the current backend. Visit feedback is next.

2026-12-28 · Codex completed Book again. Customer rebooking verified in Chrome on an isolated V68 restore at backend 4160ff5 and dashboard 6064e03. Removed the temporary servers and database. The main backend remains on V66 and needs V67, V68 and a restart with the current build. Next up is membership history.

2026-12-28 · Codex completed package staff assignment. Package staffing verified on an isolated V68 restore at backend a82628b and dashboard c91c446. The main local database remains at V66. The test database and servers were removed. Apply V67 and V68 before using the new features on the main backend.


2026-12-28 · Codex completed service add-ons. Service add-ons verified on an isolated V67 restore with backend 55b45e8 and dashboard 2d1b2f2. Main backend and database remain on V66. Test database removed.

2026-12-28 · Backend 5852d79 and dashboard 9e763c9 verified on an isolated restore. V66 already applied before backup. Walk-in completion fixed. Test database removed. Main backend restarted on 9090. Next up is service add-ons.

PROFESSIONAL_PRICING controls professional rate editing and new booking quotes. Chrome verified INR 375 enabled and INR 200 disabled for the same service and professional, including invoices. See CAPABILITIES.md. GET /api/me/context exposes disabledCapabilities for scheduling and booking previews.

## Store offering filters and insights · 2026-12-28

Backend `270417f` and dashboard `54987e0`.

- `GET /api/offering-insights/products` and `/services` return catalog facets for each linked `businessProductId` or `businessServiceId`, per-offering sales, bookings and ratings, and today's orders and bookings.
- `/store-offered-products` and `/store-offered-services` filter by category, brand, business type, status, stock or visit location, price and activity. They show stat cards and an activity panel with top selling products, top booked services and top selling services.
- Catalog Product Management now computes average price and stock counts, and Service Management computes average price, bookings and rating.

See [checks](TESTING.md#store-offering-filters-and-insights). Open: a live signed-in pass. Next: professional-specific service pricing in [NEXT_PLAN.md](NEXT_PLAN.md).

## Business analytics · 2026-12-28

Backend `a8d1f0b` and dashboard `1e626eb`.

- `GET /api/analytics` and `/api/analytics/pdf` compute sales, orders, products and services, customers, payments, geography, bookings, staff, subscriptions and branch figures for the caller's stores under `store.metrics`.
- `AnalyticsView` is shared by `/reports` (Analytics in the navigation) and the Business and Store Analytics tabs. `/home` shows key figures and a revenue trend. `/branch-reports` redirects to the Branches tab.
- Customers shows new, returning and top customers. Product details shows performance. Store products show low stock, and store metrics report month-to-date growth.

See [checks](TESTING.md#business-analytics). Open: a live signed-in pass, and traffic, conversion, returns and card/UPI/wallet analytics. Next: professional-specific service pricing in [NEXT_PLAN.md](NEXT_PLAN.md).

## Professional selection on catalog booking · 2026-12-28

Backend `b610895` and dashboard `90cb74b`. When a store has "Customer may choose employee" on, catalog and cart bookings show a Professional picker after a time is chosen. The list uses the service duration and the existing shift, leave, eligibility and overlap rules. Leaving it on "Any available professional" lets the store assign someone. Rescheduling keeps the assigned employee when they are free at the new time. See [checks](TESTING.md#professional-selection-on-catalog-booking).

Open: a live signed-in pass. Next: professional-specific service pricing in [NEXT_PLAN.md](NEXT_PLAN.md).

## Service coverage and seller filter · 2026-12-28

Backend `3e86a60` and dashboard `4fd812b`.

- Catalog services can set coverage: linked customers only, a city, operating areas or pincodes, or an operating distance from a location. Store offerings follow the catalog service or override it. V65 adds the `coverage` JSON columns. Existing services stay linked-only until coverage is set.
- The customer Services tab asks for city, area or pincode, location and maximum distance, and remembers them per user in the browser. Matching services from other stores with bookings enabled appear beside linked-store services.
- Booking one of those services checks coverage on the server and links the customer to that store. These bookings skip the 15-minute hold.
- The seller filter on Products, Services and Wishlist searches by store or business name and selects several sellers.
- See [checks](TESTING.md#service-coverage-and-seller-filter).

Open: a live signed-in pass. Distance search uses coordinates from the browser or manual entry because there is no geocoder.

## Upstream merge · 2026-12-28

Backend `43df316` merges upstream `92acd9b`, dashboard `bf443fa` merges upstream `2bbe633`, and root merges upstream `3ab9f79`. Feature status is in [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md) and the next work is in [NEXT_PLAN.md](NEXT_PLAN.md).

- Customer delivery orders now follow the same staff delivery steps on `/orders` and `/deliveries`. `POST /api/customer-app/delivery/cart` accepts `couponCode`.
- Sellers from `GET /api/customer-app/shop` include `linked`. Unlinked delivery sellers only offer products.
- Upstream keeps Flyway V58 through V62. Customer ratings and messages moved to V63 and message read state to V64. The local `clapp` history was renumbered in place, keeping existing rows.
- Shared module statuses use readable labels, and online bookings are labelled Online on the store and customer activity screens.
- Backend 9090 and dashboard 5173 were left running. See [checks](TESTING.md#upstream-merge).

Open: a live signed-in pass of customer delivery through the delivery steps.

## Store orders layout · 2026-12-28

Dashboard `6da2b30`. The store Orders tab now uses the same expandable `OrderCard` as the customer page, with the customer name, real lifecycle and payment statuses, items and payment details. See [checks](TESTING.md#store-orders-layout).

Open: a live signed-in browser pass.

## Customer coupon and promotion assignment · 2026-12-28

Backend `c429695` and dashboard `55cd694`. The customer page Coupons & offers tab and the store Customers tab can assign an existing coupon or promotion to a customer for one store. Assignment creates a personal copy limited to that customer and store, and the original promotion stays unchanged. `coupon.assign` is granted to `BUSINESS_OWNER`, `BUSINESS_ADMIN`, `STORE_OWNER`, `STORE_ADMIN` and `STORE_MANAGER`. Draft promotions can be assigned only with `coupon.update`, and creating a custom coupon still needs `coupon.create`. POS preview now always sends the selected customer so automatic personal promotions are included. See [checks](TESTING.md#customer-coupon-and-promotion-assignment).

Open: a live signed-in browser pass and a live redemption of an assigned offer.

## Customer bookings, subscriptions and payments · 2026-12-28

Backend `4e41a7c` and dashboard `1c54676`. The customer page and the customer's seller page now have Bookings and Subscriptions tabs. Bookings show the service, staff, location and linked order. Subscriptions show remaining visits and members, and staff need `subscription.read` to see them. Each order shows its payment status and method, and expanding it shows the payment details. See [checks](TESTING.md#customer-bookings-subscriptions-and-payments).

Open: a live signed-in browser pass.

## Shared date filter and readable statuses · 2026-12-28

Backend `1a0b4a9` and dashboard `2d42967`. The shared `DateFilter` now appears on Bookings, Home Visits, Invoices, sales reports, POS orders, product orders, audit events, sold subscriptions, the store Appointments, Orders and Invoices tabs, and customer purchases and bookings. Booking screens use `scheduleDateFilter`, which adds Tomorrow and Next 7 days and covers the whole month or year. `statusLabel` turns codes such as `SERVICE_COMPLETED` into "Service completed". See [checks](TESTING.md#shared-date-filter-and-readable-statuses).

Open: a live signed-in browser pass.

## Store Personnel and Customers tabs · 2026-12-28

Backend `da19a8f` and dashboard `0fe1afb`. Employee responses now include `roleNames`, and `GET /api/employees/store/{storeId}` returns the same scoped assignment fields as the main list. The store page Personnel tab shows roles, status, contact details and open bookings, and adds, edits and activates employees in place. The Customers tab shows live orders, spend and last order, opens the customer profile and chat, and adds and edits customers through the shared `CustomerFormModal`. See [checks](TESTING.md#store-personnel-and-customers-tabs).

Open: a live signed-in browser pass.

## Store staff navigation and single-store scope · 2026-12-28

Backend `a7c3197` and dashboard `7c0c8f7`. Store staff see Categories, Business, Stores and the product and service catalogs only when they hold a matching management permission. `src/features/auth/utils/singleStore.ts` holds these rules. Staff with one store get **My store** in place of the store list, and the offering lists, offering dialogs, Lots and employee screens apply their business and store automatically. Floor staff roles no longer have `product.read`. See [checks](TESTING.md#store-staff-navigation-and-single-store-scope).

Open: a live browser pass with signed-in cashier and store manager accounts.

## Chat notifications and unread counts · 2026-12-28

Backend `cf75af9` and dashboard `ad6f830`. V64 (originally V59) adds `customer_message.read_at` and a trigger that puts customer messages in the seller inbox as `message` alerts. The bell opens `/customers/:id?chat=<storeId>`. Opening a conversation marks incoming messages read, and sent messages show Seen. Unread counts appear on the Customers list, the Chat tab and the customer app's Sellers and My activity buttons. Open chats refresh every 15 seconds. See [checks](TESTING.md#chat-notifications-and-unread-counts).

Open: a live two-way chat with a signed-in customer, web push for messages, and the remaining customer relationship checks below.

## Customer relationship pages · 2026-12-28

Backend `31fa98c` and dashboard `4215539` add a vendor customer profile at `/customers/:customerId` and a customer-side **My activity** view for each seller. Both show order analytics, savings, order and booking history, personal coupons, ratings and chat. V63 (originally V58) adds `customer_rating` and `customer_message`. Personal coupons are promotions with a `CUSTOMER` target and work at POS and in the customer pickup cart. See [checks](TESTING.md#customer-relationship-pages).

Open: live browser pass of the customer-side view and a multi-business browser check. Chat notifications and unread counts were added later. A standalone seller website is recorded as future work in [the roadmap](DEVELOPMENT_ROADMAP.md#standalone-seller-website).

## Shared date filter · 2026-12-28

Dashboard `3f2f4fb` moves the date presets into `src/common/dateFilter.ts` and `src/common/components/DateFilter.tsx`. `/deliveries` filters by order date and opens on Today. `/orders` uses the same filter and still opens on All time. See [checks](TESTING.md#shared-date-filter).

## Lot stock value · 2026-12-28

Dashboard `280a442` changes `LotPurchaseInfo.tsx`, `lotGroupSummary.ts`, `LotManagementPage.tsx` and `ProductDetailPage.tsx`. The Cost and sales dialog now shows remaining and blocked quantities with their purchase cost and selling value. Selling value uses each lot's selling price, falls back to the product's current selling price, and is shown only with `pricing.read`. See [checks](TESTING.md#lot-stock-value).

## Staff home delivery · 2026-12-28

Backend `5ced912` and dashboard `92381f0`. No migration was added.

- Backend `DeliveryWorkflow`, `OrderServiceImpl`, `OrderController`, `OrderDTOMapper` and `OrderEntityMapper` validate delivery details, save the address, advance delivery steps and return courier, tracking and dispatch dates.
- Dashboard `AdvancedPOSPaymentModal.tsx` offers Home delivery at checkout. `DeliveryPanel.tsx` manages delivery on `/orders` and the new `/deliveries` queue in `DeliveriesPage.tsx`. `delivery.ts` and `cashReceipt.ts` mirror the backend rules.
- Customer-app delivery checkout arrived with the upstream merge. Store delivery fees, optional areas and paid cash refunds before dispatch are now in place.

See [checks](TESTING.md#staff-home-delivery).

## Manage Lots sorting and filters · 2026-12-28

Dashboard `7d25360` changes `lotSort.ts` and `LotManagementPage.tsx`. Column sorting now reorders product groups by their summary values and the lots inside them. Remaining and MRP are sortable, and missing values stay last. The filters open on the workspace business and store, and Clear all filters returns there. See [checks](TESTING.md#manage-lots-sorting-and-filters).

## Manage Lots product link · 2026-12-28

Dashboard `7d25360` changes `LotManagementPage.tsx`. `/manage-lots?product=<id>` now selects that product in the product filter and expands its lots. See [checks](TESTING.md#manage-lots-product-link).

## Store catalog and inventory tabs · 2026-12-28

Dashboard `658b2ab` rewrites `StoreProducts.tsx`, `StoreServices.tsx` and `StoreInventory.tsx` on live data, with helpers in `storeCatalog.ts` and `StoreTabParts.tsx`. Products show price, MRP and inventory stock and open `/product/:id`. Services show price, location and booking counts. Inventory shows stock counts and opens the product's lots. Low stock uses only a configured reorder point or minimum level. Placeholder fields and the no-op delete, toggle, export and stock actions were removed. Personnel and Customers were moved to live data later. See [checks](TESTING.md#store-catalog-and-inventory-tabs).

## Product lot count · 2026-12-28

Dashboard `7d25360` changes `useStoreStock.ts`, `StoreOfferedProductPage.tsx` and `ProductDetailPage.tsx`. Store Offered Products shows each product's lot count in table and grid views for users with `inventory.read`, and the count opens that product in Manage Lots. The product detail page shows the count under Remaining Stock and on the Lots tab. See [checks](TESTING.md#product-lot-count).

## Manage Lots group summary · 2026-12-28

Dashboard `7d25360` changes `LotManagementPage.tsx`, `lotGroupSummary.ts`, `LotPurchaseInfo.tsx` and `LotSellingPrice.tsx`. Each product group row now shows combined stock, an MRP range, the product's current selling price, the oldest manufacture date, the earliest expiry of in-stock lots and a stock status. The Purchase cost column is now Cost & sales: one info icon opens a dialog with purchase cost and sales received for a group or a single lot. The separate received amount under Sold was removed. The lot selling price cell is one line with edit and history icons, also used on the product detail page. Saving, deleting or repricing a lot reloads the store products so the group price stays current. See [checks](TESTING.md#manage-lots-group-summary).

## Live store page tabs · 2026-12-28

Dashboard `658b2ab` removes mock data from `StorePage`. Promotions embeds `PromotionManagementContent` for that store and follows the `/promotions` access rule. Alerts come from out-of-stock or low-stock inventory, unpaid or failed open orders and bookings awaiting acceptance. Expenses and Suppliers are hidden because they have no backend. The other visible store tabs were moved to live data in later changes. See [checks](TESTING.md#live-store-page-tabs).

## Store appointments tab · 2026-12-28

Dashboard `658b2ab` and backend `6cb082c`. Dashboard changes are in `StoreAppointments.tsx`, `storeAppointmentStatus.ts` and `StorePage.tsx`. The store Appointments tab now shows each booking's lifecycle status and offers the same next step and Cancel actions as `/bookings`, with errors shown on the page. Dates use the scheduling day. The placeholder ₹0.00 prices, Send Reminder, Calendar View, View and Edit controls were removed. `BookingDetailsServiceImpl.getBookingsByStoreAndStatus` accepts legacy status names. See [checks](TESTING.md#store-appointments-tab).

## Webhook status ordering · 2026-12-28

Backend `f11d98c` changes `WebhookController` and `PaymentOrderSyncService`. Late webhook events no longer move a settled payment backwards or replace its provider payment ID. Failed refunds are ignored, partial Razorpay refunds are recorded as partial, and in-progress payments sync as `PAYMENT_INITIATED`. 34 payment tests passed. See [checks](TESTING.md#webhook-status-ordering).

## Gateway confirmation guard · 2026-12-28

Backend `3b15284` changes `PaymentServiceImpl`. `POST /api/payments/{providerPaymentId}/confirm` no longer marks a pending payment paid. Razorpay and Stripe verification reject refunded payments. 74 payment and order tests passed. Webhook event ordering was handled in the next change. See [checks](TESTING.md#gateway-confirmation-guard).

## Owner GST screens and service pricing · 2026-12-28

Backend `0f49c12` and `27d1646`, dashboard `282a366`.

- GST settings forms now show the backend validation message.
- `GstComplianceService` reads HSN/SAC only from offerings in the selling store and rejects a foreign store before saving GST settings.
- `OrderCatalogPriceResolver` now treats a service line ID as the store offering ID first, matching POS and booking invoices. `CustomerCatalog` passes the offering ID when pricing services.

Chrome verified the owner's GST tab validation, catalog HSN/SAC fields and a mixed POS preview. Platform GST settings, a taxed sale and customer purchase history remain unverified. See [checks](TESTING.md#owner-gst-screens-and-service-pricing).

## Lot receipts and prepaid booking cancellation · 2026-12-28

Backend `1b1b21e` and `42cf890` and dashboard `27cc297` fix the three findings from the context refresh. No migration was added.

- `LotSalesQuery` counts every settled sale through `LifecycleStatuses.isSettledSale`, including `PICKUP_COMPLETED` and `DELIVERED`.
- Package revenue and discounts are split across components in proportion to each component's selling price times quantity. New package sales store that price as `unitPrice` in the package contents snapshot. Older sales use current component prices, and sales without a snapshot use the current package definition. If no component is priced, the split is even by quantity.
- Customers cannot cancel a prepaid walk-in booking. The customer app tells them to contact the store, and staff cancellation still refunds the cash. Rescheduling remains available.

Chrome on Kavya showed Hair Rubber Bands received ₹165.00 and Tic-Tac Hair Clips received ₹280.96. Backend 9090 and dashboard 5173 were left running. See [checks](TESTING.md#lot-receipts-and-prepaid-booking-cancellation).

## Context refresh · 2026-12-28

All application work described below is committed. Root `main` was at `92d66df`, backend `dec26-dev` at `165774b` and dashboard `2026-08-09-8tt0` at `eaf3498`, each level with its upstream branch. The only local backend change was `logs/app.log`. Earlier notes that say "pending", "working tree" or "uncommitted" describe the state when those checks ran.

Flyway now ends at V57, so the next migration is V58. Order, booking and payment statuses use the independent ClApp names in [Domain and decisions](DOMAIN_AND_DECISIONS.md#lifecycle-and-payment-statuses-requested-2026-12-27). Older testing notes still quote the pre-V57 names. Local MySQL was listening on 3306. The backend on 9090 and the dashboard on 5173 were stopped.

This refresh updated the shared context from source inspection. No application code changed and no tests or browser checks were rerun. Source inspection found three follow-ups in [Gap analysis](GAP_ANALYSIS.md#source-findings-from-the-2026-12-28-context-refresh): lot receipts omit `PICKUP_COMPLETED` and `DELIVERED` sales, lot receipts charge the full package price to each package component unit, and a customer cancellation of a staff-prepaid walk-in booking skips the prepaid refund.

## Upstream work merged from origin · 2026-12-28

These notes describe upstream root `3ab9f79`, backend `92acd9b` and dashboard `2bbe633` before the merge. Capability canvases remain stale.

Salon staff availability first slice is implemented. `/scheduling` now saves weekday shifts, dated leave and service eligibility. Until a store saves any shift, employees stay available during store hours. Leave blocks that date. Eligibility applies only to services that have at least one mapped employee. Customer slots, employee choice and booking assignment follow those rules. V62 stores `employee_shift`, `employee_leave` and `employee_service`. Local Flyway is at version 62 and health is UP on 9090. Vite is on 5173. Focused backend tests passed 17. Dashboard `npm test` passed 171 tests, typecheck and scoped ESLint passed. Temporary setup used NVC, Karmanghat with two employees. API checks reduced 2026-12-29 Meat Cutting slots to the owner morning shift, hid afternoon slots after eligibility mapping, and emptied the day while the owner was on leave. Chrome `/scheduling` listed both Tuesday shifts, the leave row and the eligibility checkbox, then removed leave. The customer listed 10:30, 11:00 and 11:30 after booking 6 at 10:00 with the owner, then booked 10:30. Temporary records were removed and the NVC catalog restored. See [checks](TESTING.md#salon-staff-availability). Remaining salon items are professional selection on catalog booking, professional-specific pricing, add-ons, rebooking, membership history and visit feedback.

Shared-module follow-up verified live serial transfer and reminder delivery. Sending-store Find now shows transfer history after the serial has moved. Temporary Chrome setup gave an owner both NVC stores and offered Chicken at LBNagar. `/serials` transferred SN-TRANSFER-1 from Karmanghat to LBNagar. Karmanghat then listed no serial and Find showed REGISTERED, TRANSFERRED_OUT to store 2 and TRANSFERRED_IN from store 1. LBNagar listed SN-TRANSFER-1 AVAILABLE on product 900003. A confirmed 2026-12-29 10:00 booking wrote Appointment reminder · Tomorrow at 10:00 to the customer Updates tab after the reminder job ran. Temporary users, customer, membership, serial, booking, notification and the LBNagar Chicken offering were removed. Service 1 returned to duration 2 and offering 1 returned to status 0. Local Flyway remains at version 61 and health is UP on 9090. Vite is on 5173. Focused backend tests passed 10. Dashboard `npm test` passed 171 tests, typecheck and scoped ESLint passed. See [checks](TESTING.md#shared-modules).

Shared modules first slice is implemented for the remaining gaps after public storefront. Customer slots now follow store hours, with a 09:00-18:00 fallback, 15-minute holds and a waitlist. Staff can open cash quotes with versions, expiry, deposits and balances, register serialized items beside lot stock, and run job cards from intake through handover. Customers see quotes, job cards, waitlist offers and an Updates inbox with booking, quote and job notices. `/branch-reports` lists accessible-store orders, settled sales, bookings, open jobs and live quotes. V61 stores the new tables. Local Flyway is at version 61 and health is UP on 9090. Vite is on 5173. Focused backend tests passed 10. Dashboard `npm test` passed 171 tests, typecheck and scoped ESLint passed. Temporary Chrome setup created an owner and a linked customer on NVC, Karmanghat. `/scheduling` showed hours 09:00-18:00 and the waitlist Offer slot action. `/quotes` listed Q-1-1 after send, customer approval and a ₹50.00 cash deposit. `/serials` listed SN-VERIFY-1 as reserved. `/job-cards` listed Verify intake after estimate and customer approval. `/branch-reports` showed NVC, Karmanghat with 1 open job and 1 quote. The customer Updates tab listed five notices, the deposit-paid quote, the approved job card and the offered waitlist row. Temporary users, customer, membership, serial, quote, job, waitlist, hold and notification rows were removed. The dashboard returned to sign-in. See [checks](TESTING.md#shared-modules).

Customer home delivery first slice is implemented for cash on delivery. Customer catalog lists linked pickup stores plus other active stores with DELIVERY enabled. Placement writes ORDER_ACCEPTED with cash pending; staff record cash on delivery and Complete writes DELIVERED. Unlinked delivery provisions a store customer and keeps email empty because customers.email is globally unique. Local MySQL was on Flyway V18 with NVC stores, then applied V19 through V59. V59 aligned customers.total_spent to DECIMAL(12,2) so Hibernate validation could start. Backend health is UP on 9090 and Vite is on 5173. Temporary Chrome setup placed Order #1 for Chicken ₹250.00 at NVC Karmanghat, recorded cash on delivery, completed DELIVERED, and reloaded the customer purchase as DELIVERED with PAYMENT_COMPLETED. `/capabilities` showed Customer home delivery Inheriting Enabled. A later temporary pass listed unlinked LBNagar Mutton as Home delivery, placed SellerCart Order #2 for Karmanghat Chicken, and placed unlinked Order #3 for LBNagar Mutton with a provisioned store customer whose email stayed empty. Temporary records were removed and the NVC catalog restored. Online/remote booking first slice is implemented. Catalog and store services can be ONLINE. Customer and staff can book ONLINE with no address. Walk-in cash stays pay now or pay after completion. Staff use SESSION_INITIATED, SESSION_IN_PROGRESS and SESSION_COMPLETED, then BOOKING_CLOSED, and may save an optional meeting link. Customers see that link after confirmation. STORE, HOME and BOTH stay unchanged. Customer services remain linked-store only. V60 stores `booking_details.meeting_link`. Local backend restart validated schema version 60 and health is UP on 9090. Vite is on 5173. Focused backend tests passed 20. Dashboard `npm test` passed 171 tests, typecheck and scoped ESLint passed. Temporary Chrome setup activated Meat Cutting Service as ONLINE on NVC, Karmanghat. The customer listed that service with Online only and no address, then booked 2026-12-29 10:00. MySQL stored booking 1 as BOOKING_PLACED, location ONLINE and address NULL. Staff accepted and saved a meeting link while BOOKING_ACCEPTED. The customer still saw no link. After Confirm the customer bookings page showed `Meeting: https://meet.verify.clapp.local/booking-1`. Staff advanced SESSION_INITIATED, SESSION_IN_PROGRESS and SESSION_COMPLETED. Complete session created order 4 COMPLETED ₹500.00 with PAYMENT_COMPLETED CASH and Invoice #1. Close booking left BOOKING_CLOSED. Temporary users, customer, membership, booking, order, payment, invoice and notification rows were removed. Service 1 returned to business_id NULL, visit_location STORE and duration 2. Offering 1 returned to status 0 and STORE. A later temporary pass used staff New Booking to place booking 2 ONLINE at 11:00 with no address and Pay now. That wrote order 5 ₹500.00 PAYMENT_COMPLETED CASH and showed Paid at booking. The meeting link stayed empty. Staff still advanced Accept, Confirm, SESSION_INITIATED, SESSION_IN_PROGRESS, SESSION_COMPLETED and BOOKING_CLOSED, and completion reused order 5 with Invoice #2. Staff then sold Online Verify Care for ₹500.00 and booked subscription booking 3 ONLINE. Booking 3 had no order item, the expanded row showed no Paid at booking, and Active Subscriptions dropped Meat Cutting Service from 1 left to 0 left. Temporary users, customer, membership, bookings, subscription, orders, payments, invoices and notification rows were removed. Service 1 and offering 1 returned to the inactive STORE catalog. A later temporary pass sold Online Sub Care, created a seat login, and signed in that customer. Customer Subscriptions chose Online and booked Meat Cutting Service for 2026-12-29 10:00. My bookings showed BOOKING_PLACED and Online with no cash due. Purchases stayed at 1. Subscriptions then showed Meat Cutting Service 0 left. MySQL stored booking 4 ONLINE, address NULL, subscription seat 2 and order_item_id NULL. The visit row was RESERVED. Order 7 stayed the ₹500.00 subscription sale. Temporary users, customer, membership, booking, subscription, order, payment, invoice and notification rows were removed. Service 1 and offering 1 returned to the inactive STORE catalog. See [checks](TESTING.md#online-remote-booking). Delivery checks remain in [customer home delivery](TESTING.md#customer-home-delivery).

Order lifecycle and payment status are now separate. Local Flyway V57 remapped Kavya rows. Chrome on `/orders` showed Ready for pickup 4, including paid pickup 52 as `READY_FOR_PICKUP` with `PAYMENT_COMPLETED`, and unpaid pickups 33/42/43 as `READY_FOR_PICKUP` with `PAYMENT_PENDING`. POS Orders listed the same split. `/bookings` showed `BOOKING_PLACED` on booking 11 with Accept, and `SERVICE_COMPLETED` rows with Close booking and View invoice. See [checks](TESTING.md#lifecycle-and-payment-statuses).

Orders now filters by date and status and lists the latest order first. Local Chrome on Kavya showed All time 21 orders starting at #57, Today 9 orders, Yesterday and Last week empty, Last 7 days 21, Last month empty, This month and This year 21, and a custom 24-25 Dec range with 12 orders. That pass used the earlier Pending, Blocked, Completed and Cancelled tabs. The current tabs are Order placed, Order accepted, Ready for pickup, Pickup completed, Completed, Delivered and Cancelled, plus any other lifecycle status present. Order 52 still expanded with Complete and a disabled refund. See [checks](TESTING.md#orders-list-filters).

Business capabilities passed in local Chrome on Kavya at desktop and a 390px viewport. `/capabilities` listed the seven switches as Inheriting Enabled and duration as Inheriting No additional limit. Disabling store Lot management hid Lots and blocked `/manage-lots` with `This feature is disabled in this workspace. Select another store to continue.` Inherit restored Lots. A temporary 30 minute duration override saved and then returned to inherit. Reload kept the restored defaults. See [checks](TESTING.md#business-capabilities).

POS session recovery passed in local Chrome on Kavya. A temporary store `POS Recovery Verify` (53) was created so the owner could switch stores. Kavya cart Hair Rubber Bands ₹25.00 survived a switch away and back. Checkout name Recovery Buyer, phone 9000000099 and notes `Keep this note` also returned. Guest cash order 56 resumed after a switch with Cash received blank. Order 56 was cancelled. Store 53 was deactivated because the owner Delete stayed disabled. Reload hid the inactive store and left Kavya selected. Isolated store-deactivation was not repeated. See [checks](TESTING.md#pos-session-recovery).

Mixed-currency report follow-up passed in local Chrome on Kavya. Store Customers showed Ramu and Walkin Verify at 4 completed orders each, with spend ₹5,518.20 and ₹2,260.00. `/customers` had still shown Total Orders 0, so that page now counts the same completed orders. After the change Ramu showed 4 orders and ₹5,518.20, Walkin Verify showed 4 orders and ₹2,260.00, and reload kept those counts. Expanded Manage Lots and Product Details showed Hair Rubber Bands received ₹90.00 from `4x25 (-10 discount)`, and Tic-Tac Hair Clips received ₹952.00. Kavya currently has INR sales only, so this pass did not recreate the earlier temporary GBP fixtures. See [checks](TESTING.md#mixed-currency-reports).

Unpaid pickup cancellation passed in local Chrome on Kavya. Ramu reserved Black Hair Pins as order 53 for ₹20.00. The owner clicked Cancel, confirmed stock release, and Orders kept 53 CANCELLED PENDING after reload. Paid pickup 52 showed Complete and a disabled refund, with no Cancel. Ramu purchases showed order 53 CANCELLED and Store pickup · Cancelled after reload. Order 53 remains cancelled. Order 52 remains paid and reserved. See [checks](TESTING.md#pickup-cancellation).

Paid pickup refund is still blocked on live Kavya. Chrome placed customer pickup 52 for Hair Rubber Bands at ₹25.00, the owner recorded cash, and Orders showed PAID BLOCKED. Refund cash and cancel stayed disabled with `You do not have permission for this action`. The owner permission list has no `order.refund`. Live Kavya roles are BUSINESS_OWNER, CASHIER and STORE_MANAGER. Seeded `order.refund` is on SYSTEM_ADMIN and CUSTOMER_SERVICE_REP, and no CSR account exists. Customer purchases showed order 52 Reserved, Store pickup · PAID. Refund confirmation and the cancelled refunded customer row remain unverified. Order 52 is still paid and reserved. See [checks](TESTING.md#paid-pickup-refund).

Walk-in pay-at-booking is available beside pay-after-completion. Local Chrome on Kavya collected cash when booking 25 was created, completed that booking on the same order with Invoice #19, refunded cancelled prepaid booking 26, and still charged booking 27 only on completion. Booking cash, completion, invoice and prepaid refund accept `booking.update`, so a customer service rep can finish a walk-in without POS `payment.create` or `invoice.create`. No live CSR account exists on Kavya. Temporary bookings 25-28 and their orders, invoices and inbox rows were removed. Bookings returned to 11. See [checks](TESTING.md#walk-in-pay-at-booking). `/audit-events` lists durable audit rows for accounts with `user.read`. Chrome on Kavya showed the owner login and the temporary booking writes. See [audit checks](TESTING.md#dashboard-audit-view).

Persistent seller inbox dashboard verified in local Chrome on Kavya. The bell reads `/api/me/seller-notifications`, unread and cleared state survived reload, and the temporary booking and inbox rows were removed. See [checks](TESTING.md#seller-inbox). Business capabilities are committed in backend `165774b` and dashboard `eaf3498`. Local Flyway V55 and V56 successful. Chrome on Kavya verified `/capabilities` on desktop and a 390px viewport, including lot disable, inherit restore and a temporary duration override. See [configuration](CAPABILITIES.md) and [capability checks](TESTING.md#business-capabilities).

Native seller push deferred by user before implementation. No native delivery test or test records.

Chrome on 5173 granted notification permission. Control delivery confirmed and all temporary records removed. Chrome site permission retained, no active seller subscription. All 20 table contents matched baseline. Full Chrome exit verified on Windows at localhost port 5173. Order 47 and booking 23 arrived about 4.3 seconds after restart. No immediate delivery while Chrome was fully exited. Site permission retained, test subscription removed, 20 table contents matched baseline.

V54 and persistent local development signing keys active. Chrome recorded order and booking notifications with the dashboard backgrounded and closed on localhost port 5174 using the main backend. Port 5173 retains its own permission. Temporary data removed. [Checks](TESTING.md#seller-web-push).

Seller alerts and subscription redemption checked in local Chrome. All 21 checked tables matched after cleanup. See [verification](TESTING.md#seller-alerts-and-subscription-visits).

Active subscription verified in desktop Chrome and a 390px viewport. All 11 checked tables matched after cleanup.

[Responsive marketplace](TESTING.md#responsive-marketplace) completed by Codex. Responsive Clapp marketplace verified in desktop Chrome and a 390px Chrome viewport. Test records removed and 24 tables matched their pre-test contents. Local V53 applied. Physical phone untested.

[Paid pickup refund](TESTING.md#paid-pickup-refund) implemented by Codex. API and component checks passed. Live Chrome paid pickup 52; owner refund stayed disabled without `order.refund`. Refund confirmation and the customer refunded row remain open.

[Pickup cancellation](TESTING.md#pickup-cancellation) passed in local Chrome on Kavya for unpaid order 53. Paid pickup 52 still has no Cancel.

[Staff pickup](TESTING.md#staff-pickup) passed in Chrome with separate cashier and customer logins. Cleanup verified.

[Customer browser verification](TESTING.md#customer-browser-verification) passed after correcting appointment dates. Temporary records removed.

[Maven resource copying](TESTING.md#maven-resource-copying) recovered locally. Port 9090 released.

[Individual price changes](TESTING.md#individual-price-changes) passed for both Express sales. All 21 table dumps matched after cleanup.

[Historical POS prices](TESTING.md#historical-pos-prices) passed at both Express branches. Cleanup matched 21 table dumps.

[Two-store POS sales](TESTING.md#two-store-pos-sales) passed through payment, completion, receipt and invoice PDF. Test data removed.

Codex verified [POS price priority](TESTING.md#pos-price-priority) in Chrome across Express branches. Cleanup verified.

Codex verified [store product selling price](TESTING.md#store-product-selling-price) on the local dashboard. Fixtures removed.

Codex verified [store edit warnings](TESTING.md#store-edit-warnings) in Chrome. Cleaned up temporary records.

Codex fixed [service duration edits](TESTING.md#service-duration-edits). Local backend reloaded. Live owner login rejected, no account changes.

Codex restricted [catalog error indicators](TESTING.md#catalog-error-indicators) to store offerings and retail packages. Chrome checks passed on all five routes. Temporary records removed and nine table dumps matched.


## Express Saloons setup and public catalog

Codex added a configured-tenant public catalog for branch stock, current prices and in-store services, plus the dashboard entry at /express-saloons. ClappN/smoke/setup-express-saloons.ps1 uses the existing platform admin APIs to provision the business and two branches. Set APP_EXPRESS_SALOONS_BUSINESS_ID only after verifying the intended Express Saloons business ID. The endpoint serves an empty catalog while unset.

The setup script also creates and verifies 54 catalog services and 54 active service offerings per branch, without creating prices or durations. Simulated authenticated API calls passed on initial import and rerun. The eight requested packages are pending their inclusions and selling terms. Clapp rejects retail packages without at least one service or product. The pending names are Haircut and styling packages, Hair spa packages, Facial and cleanup packages, Grooming packages, Complete makeover packages, Bridal and occasion packages, Monthly grooming packages, and Membership packages.

Local provisioning complete for business 151 and stores 51 and 52. See [database checks](TESTING.md#express-saloons-local-import). Keep eight packages pending per user. Public catalog configuration remains unchanged. Branch managers still need to configure stock, pricing, durations, hours and contact details. The public catalog is an initial slice. Other website sections and remaining reporting are open. The signed-in customer app now supports ordinary appointment booking, a pickup cart and purchase history for linked customers.


Codex completed [Mixed currency reports](TESTING.md#mixed-currency-reports) and verified cleanup. Local Chrome later confirmed expanded lot receipts. Store customer counts used completed orders. `/customers` Total Orders now uses the same completed-order count.

Codex verified [mixed-currency store metrics](TESTING.md#mixed-currency-store-metrics) in Chrome. Temporary orders removed and original Kavya figures confirmed.


From the workspace root, on PowerShell 7, provision via the target Clapp backend using a platform administrator token. The script reads the temporary owner password securely when creating the business and uses the supplied Kaashi owner details. For an existing business, pass its verified ID with -BusinessId. Review both returned store records and use the returned business ID as APP_EXPRESS_SALOONS_BUSINESS_ID.

    $adminToken = Read-Host 'Clapp platform admin access token' -AsSecureString
    ./ClappN/smoke/setup-express-saloons.ps1 -BaseUrl http://localhost:9090 -AdminToken $adminToken

Initial verification used backend cfbe0a7 and dashboard 4867f9c with pending workspace changes. Dashboard build, typecheck, scoped ESLint and the branch stock and pricing UI test passed. Seven backend tests passed across ExpressSalonCatalogControllerTest, CustomerAppServiceTest and ProductSellingPriceResolverTest using an isolated Maven build directory and the Byte Buddy test agent. The setup script created both branches and reused them on the second run against simulated API responses. The local backend health request timed out. Live database and branch verification remains pending.

Codex verified the [GBP cash sale](TESTING.md#gbp-cash-sale) and removed the temporary records. Kavya is selected. Audit events retained.

Codex verified [two-store currency switching](TESTING.md#two-store-currency-switching) and removed the temporary store. Only Kavya remains. [Country picker saves](TESTING.md#edit-store-country-picker) also passed. Other reporting surfaces remain outside the store metrics check.

Codex fixed and verified [brand-only service edits](TESTING.md#brand-only-edits-without-minimum-cost). The original empty brands and All business selection were restored.

Codex verified [V49 startup and catalog controls](TESTING.md#local-v49-catalog-check). V48 was already applied. Backend and Vite started on localhost ports 9090 and 5173. Test forms were closed without saving.

Staff home visits are now browser-verified. Catalog and store services store visit location STORE, HOME or BOTH, defaulting existing rows to STORE. `/home-visits` lists HOME bookings. HOME requires an address and a customer phone, and only services that support home. The assigned employee cannot overlap another pending, confirmed or in-progress booking. Local Chrome on Kavya set Alterations to store and home, created walk-in home booking #9 with Invoice #7 for ₹150.00, blocked an overlapping Praveena slot, completed subscription home booking #10 with Invoice #5, saw Flexible Package Alterations drop to 1 left, and created in-store subscription booking #11. Local backend applied V47. [Testing](TESTING.md#staff-home-visits)

Phase 1 extra-seat assignment, renewal and booking quota errors are now browser-verified. Local Chrome on Kavya added Ramu as seat 2 on Flexible Package #2, listed that package on Ramu's New Booking form, showed `No remaining visits for this service` for exhausted Alterations, and renewed Kavya Care Monthly #1 into Kavya Care Monthly #3 ACTIVE 2027-01-25 to 2027-02-24 with invoice 6 for ₹2,000.00. The booking form now shows the backend create error. Remaining visits subtract reserved bookings. Dashboard typecheck and lint passed. [Testing](TESTING.md#subscription-renewal-extra-seats-and-booking-quota-errors)

One booking can request more than one service. New Booking uses service checkboxes. Walk-in completion invoices every selected service. A subscription booking reserves and consumes one visit per selected service and reuses the subscription sale invoice. Local Chrome on Kavya created walk-in booking #7 for Alterations and Saree Pico, completed it with Invoice #4 for ₹230.00, sold Flexible Package to Walkin Verify, created booking #8 for Dress Stitching and Alterations, and completed it with Invoice #5, the ₹1800 sale. Alterations remaining dropped from 3 to 2 and Dress Stitching stayed unlimited. Walk-in cash is recorded after the service is completed. Pay-at-booking was not added. `BookingCompletionInvoiceServiceTest`, `BookingDetailsNameEnricherTest`, `SubscriptionBookingServiceTest`, `FlywayMigrationHistoryTest`, dashboard typecheck and lint passed. Local backend applied V46. [Testing](TESTING.md#booking-multiple-services)

Completing a booking now attaches an invoice. A subscription visit reuses the subscription sale invoice. A walk-in booking places a cash service order, records cash, completes the order and generates a new invoice. Local Chrome on Kavya completed subscription booking #5 and showed Invoice #2, the ₹2000 Kavya Care Monthly sale. Walk-in booking #6 for Walkin Verify completed and showed Invoice #3 for ₹80.00. Already completed subscription booking #4 also showed Invoice #2. Both PDFs downloaded. POS still listed Saree Pico at ₹80.00 and Hair Care Combo at ₹210.00. `BookingCompletionInvoiceServiceTest`, `BookingDetailsNameEnricherTest`, dashboard typecheck and lint passed. Local backend applied V45. [Testing](TESTING.md#booking-invoice-after-completion)

Booking lists and details now show customer name, service name, and assigned staff name. Local Chrome on Kavya listed Ramu — Alterations and Ramu — Saree Pico. Booking #5 showed Praveena. Expanding booking #5 showed Customer Ramu, Service Saree Pico, Staff Praveena. Searching Praveena left only that booking. Thumbnails are deferred. `BookingDetailsNameEnricherTest`, dashboard typecheck and lint passed. [Testing](TESTING.md#booking-customer-service-and-staff-names)

The New Booking window now fills the active store by name. Customer is searched by name or phone, and a missing customer can be created on the same form. Staff is searched by name or phone. After a customer is selected, the form lists that customer's active subscriptions and the subscribed services with remaining visits. Local Chrome on Kavya showed store Kavya, found Ramu by name and by phone 9985820070, listed Kavya Care Monthly, showed Alterations · 0 left disabled and Saree Pico · unlimited, searched staff Praveena, and created booking #5. A missing name Walkin Verify offered Create new customer and saved Walkin Verify · 9000000001. Dashboard typecheck and lint passed. [Testing](TESTING.md#booking-form-names-and-search)

Subscription package create now offers Monthly Care, Unlimited Care, Family Care, and Flexible Package. The package list shows cards with Sell this package, and Sell Subscription lists those packages for a direct pick. Local Chrome on Kavya opened the four create options, saved Flexible Package with 2 seats, Dress Stitching unlimited, Alterations 3 visits, 1 month ₹1800 and 3 months ₹5000, then used Sell this package to open Sell with that package, 1 month and cash ₹1800 selected. The sale was not recorded. Dashboard typecheck and lint passed. [Testing](TESTING.md#subscription-package-create-options)

Store subscriptions are a separate in-store module from one-time POS packages. A store can define a subscription package with seats, included services, visit quotas or unlimited visits, term prices and terms text. Selling records a cash order as item type 5, completes it, generates an invoice, assigns the buyer as seat 1, and opens a shared visit ledger. In-store bookings can link a subscription seat. Creating a booking reserves a visit, cancel restores it, and complete or no-show consumes a limited visit. Local Chrome on Kavya created Kavya Care Monthly with 2 seats, Alterations 2 visits, Saree Pico unlimited, and 1 month at ₹2000. Subscription #1 sold to buyer 1 for 2026-12-25 to 2027-01-24. Booking #1 completed and Alterations remaining visits dropped from 2 to 1. Booking #2 cancelled and remaining stayed 1. Booking #3 no-show dropped remaining to 0. A further Alterations booking returned 400. Unlimited Saree Pico booking #4 completed and remaining stayed unlimited. `/packages` still listed Hair Care Combo, and POS still added that package at ₹210.00. Dashboard typecheck and lint passed. Backend `SubscriptionBookingServiceTest`, `OrderCatalogPriceResolverTest`, `OrderServiceImplTest`, `RbacSeedDataConsistencyTest` and `FlywayMigrationHistoryTest` passed. Local backend applied V44. Renewal, extra-seat assignment, and the booking form error text were later browser-verified. Gateway checkout stays parked. [Testing](TESTING.md#store-subscription-packages)

Sold packages now snapshot the included products, services and quantities onto the order line and invoice line. Order details, the Orders breakdown and the invoice view list those contents. Local Chrome on Kavya placed cash order 6 for Hair Care Combo, completed it, and generated invoice 1. Both the order and the invoice showed `2× Tic-Tac Hair Clips · Product` and `1× Alterations · Service`. V43 stores the snapshot. Dashboard typecheck, lint and package-content display tests passed. Backend package-content, invoice PDF, order and Flyway tests passed. Local backend applied V43. [Testing](TESTING.md#order-and-invoice-package-contents)

POS now lists active store packages with products and services. Search, recent items and the cart use the package price. Checkout sends package lines as item type 4. The server prices the current package amount and blocks product components from lots. Cashier and sales associate now have `package.read` so POS can load packages. Local Chrome on Kavya showed Hair Care Combo as Pkg ₹210.00 with MRP ₹350.00, added it to the cart, and the server preview payable was ₹210.00. The cart was cleared and no order was placed. Dashboard typecheck, lint and POS recovery tests passed. Backend price, order and RBAC tests passed. Local backend restarted and synced CASHIER to 15 permissions. [Testing](TESTING.md#pos-package-sales)

Package create and edit keep the catalog list closed until a search. Matching products and services then appear with checkboxes, and Add selected puts every checked item on the package. Local Chrome on Kavya opened New Package with an empty search and no catalog list. Searching `hair` listed matching products. Hair Rubber Bands and Tic-Tac Hair Clips were checked and added together. Searching `alter` listed Alterations with minimum cost ₹80.00, and that service was added. Edit Package for Hair Care Combo also hid the catalog until a search. The draft was cancelled. Dashboard typecheck and lint passed. [Testing](TESTING.md#package-search-multi-select)

Package search results, selected package lines and the package list now show product purchase cost and service minimum cost beside selling price, MRP and discount. Local Chrome on Kavya opened Edit Package for Hair Care Combo. Tic-Tac Hair Clips showed Purchase ₹21.00. Alterations showed Minimum cost ₹80.00. Total purchase cost was ₹122.00. Dashboard typecheck and lint passed. [Testing](TESTING.md#package-line-purchase-and-min-cost)

The Add Store Service dialog now requires minimum cost, selling price and MRP. Selecting a base service prefills those values from the catalog. Save writes the store selling price and updates catalog minimum cost and MRP when they change. Local Chrome on Kavya opened Add Store Service, confirmed the three fields, selected Alterations and saw minimum cost 40, selling 150 and MRP 250. Saree Pico was removed and added again with minimum cost 30, selling 80 and MRP 120. Change price then showed those saved values. Dashboard typecheck and lint passed. [Testing](TESTING.md#store-offered-service-add-prices)

Catalog services now store minimum cost, MRP and selling price. Minimum cost is the service analog of product purchase cost. Package purchase cost is quantity times product purchase cost plus quantity times service minimum cost. `/packages` searches products and services offered by the active store, matching store names and business catalog names. Package creation has Show as product, service and package checkboxes that control catalog display. V42 adds `business_service.min_cost` and package catalog flags. Local Chrome on Kavya set Alterations minimum cost to ₹40. Hair Care Combo purchase rose from ₹42.00 to ₹82.00. New Package search found Alterations and Tic-Tac Hair Clips. A draft with those two items showed purchase ₹61.00. Unchecking Show as product hid Hair Care Combo from Store Offered Products and left it on Store Offered Services; restoring the checkbox returned it to the product catalog. Dashboard typecheck, lint and package pricing tests passed. Backend package, price and lot tests passed. Local backend applied V42. Unauthenticated package and service list reads returned 401. [Testing](TESTING.md#service-min-cost-and-package-catalog-flags)

Packages now hold products, services, or both, each with a quantity. `/packages` searches store offerings by name and shows selling price, MRP and discount percent. Suggested package price is the sum of current selling prices. The form and list show total purchase cost, MRP, selling price, discount and package price. Optional expiry is stored. V41 adds package items, totals and a price-review notice. When a lot or service price changes, the package suggested price updates; if the package price matched the previous suggested price it follows the new suggested price, and the business is asked to review or edit. Packages with products appear on Store Offered Products; packages with services appear on Store Offered Services. Local Chrome on Kavya created Hair Care Combo with 2× Tic-Tac Hair Clips and 1× Alterations, suggested ₹210, purchase ₹42, MRP ₹350, expiry 2027-03-31. Changing Alterations 150 → 155 raised the package to ₹215 and showed the review notice; restoring 150 returned ₹210. Alterations was restored to ₹150. Dashboard typecheck, lint and package pricing tests passed. Backend package, price and lot tests passed. Local backend applied V41. Unauthenticated package list returned 401. [Testing](TESTING.md#package-items-pricing-and-catalog)

Manage Lots now opens with All products selected and lists every store product as a collapsed group. Clicking a product expands that product’s lots. `GET /api/product-lots?storeId=` under `inventory.read` returns the store lots, including inactive lots. Add Lot asks for the product when all products are selected. Local Chrome on Kavya showed 77 collapsed product groups and 77 lots, expanded Tic-Tac Hair Clips to lot `KAVYA-tic-tac-hair-clips`, then collapsed it again. `/manage-lots?product=2` kept All products and expanded Tic-Tac Hair Clips. Dashboard typecheck and lint passed. Backend `ProductLotControllerTest` and `ProductLotServiceImplTest` passed. Unauthenticated store lot list returned 401. [Testing](TESTING.md#manage-lots-grouped-products)

Manage Lots now uses the same lot columns as Product Details: Total, Blocked, Sold with received amount, Remaining, Purchase cost info, MRP, Selling Price, dates and Active status. Local Chrome on Kavya opened `/manage-lots` for Hair Rubber Bands and Tic-Tac Hair Clips. Tic-Tac sales still listed `3x35 (-5 discount)` ₹100 and `2x30 (-6 discount)` ₹54, total received ₹154. Hair Rubber Bands showed received ₹90 from `4x25 (-10 discount)`. Dashboard typecheck and lint passed. [Testing](TESTING.md#manage-lots-columns)

Lot sales history now subtracts line discounts and each item’s bill-discount share. Tic-Tac Hair Clips lot sales are `3x35 (-5 discount)` ₹100 and `2x30 (-6 discount)` ₹54, total received ₹154. The ₹6 is the bill-discount share on one ₹30 sale from the mixed order. Dashboard typecheck and lint passed. Backend `LotSalesQueryTest` passed. Local Chrome on Kavya, signed in as the Kavya owner, confirmed that dialog on Manage Lots and Product Details. [Testing](TESTING.md#lot-sales-discount)

Store Offered Products now shows remaining, total, blocked and sold stock from store inventory. Manage Lots and Product Details lots list Total, Blocked, Sold and Remaining. Local MySQL has Hair Rubber Bands at total 24, blocked 0, sold 4, remaining 20. Dashboard typecheck, lint and lot stock tests passed. Local Chrome on Kavya showed those Hair Rubber Bands counts on Manage Lots and Store Offered Products, and Tic-Tac Hair Clips at 24, 0, 5 and 19 on Manage Lots, Product Details and Store Offered Products. [Testing](TESTING.md#store-offered-product-and-lot-stock)

Manage Lots and Product Details hide the purchase-cost amount and open it from an info icon, including quantity and entire lot price. Add Lot keeps entire lot price equal to quantity times purchase cost, and purchase cost equal to entire lot price divided by quantity. Each lot row shows the amount received from completed sales of that lot, with an info dialog of quantity-by-price lines such as `10x120`. `GET /api/product-lots/{lotId}/sales` groups completed order allocations by the order-item selling price. Dashboard typecheck, lint and lot purchase-math tests passed. Backend `LotSalesQueryTest` and `ProductLotControllerTest` passed. Unauthenticated sales read returned 401. Local MySQL shows Hair Rubber Bands lot sold 2 from completed order 1 at selling price 25. Browser verification of the new lot list UI was not completed because local admin sign-in failed. [Testing](TESTING.md#lot-purchase-cost-and-sales-received)

The lot Edit Price dialog now includes MRP as well as selling price. Manage Lots labels the three amounts as purchase cost, MRP and selling price. Local Chrome on Kavya opened Black Bead Chains lot `KAVYA-black-bead-chains`, changed MRP 199 → 209, then restored 199. Selling price stayed 129. [Testing](TESTING.md#lot-mrp-in-price-dialog)

Manage Lots now lists every lot for the selected offering, including inactive lots, and shows selling price, Edit Price and Price History. Store Offered Products and Product Details open product price history from `/api/store-product/product-price-list/{productId}`. Store Offered Services can change selling price through `/store/service/price/*` and catalog MRP through the business service update. Local Chrome on Kavya changed Alterations from ₹150 / MRP ₹250 to ₹155 / ₹255, listed both selling prices in history, then restored the original values. Hair Rubber Bands lot selling price moved 25 → 26 → 25 and the product history listed those versions. [Testing](TESTING.md#lot-service-price-and-history)

POS checkout now offers cash, Razorpay and Stripe. Cash remains the default. A gateway order stays pending until Razorpay signature plus a captured payment, or a paid Stripe Checkout session, is verified. Placeholder provider keys return a configuration error and leave the order unpaid. Local Chrome on Kavya placed gateway order 2 for ₹80.00, showed the Razorpay key error, resumed Collect payment, and opened the Stripe cancel callback. A live captured gateway payment was not run because local keys are placeholders. [Testing](TESTING.md#cash-and-gateway-checkout)

GST compliance for the cash POS flow is implemented on pending backend and dashboard changes. V40 stores platform TCS settings, seller GSTIN and taxpayer type, HSN/SAC, and order/invoice place-of-supply, TCS and settlement snapshots. In-store cash collected by the seller does not attract TCS unless the platform is marked as collecting consideration. Composition and unregistered sellers cannot charge GST. TCS is deducted from seller settlement and is not added to the customer payable. Local backend applied V40 and synced business owner to 82 permissions. Focused backend tests, dashboard typecheck and lint passed. Signed-in GST screens, a live Kavya sale and invoice PDF were not verified because local admin sign-in failed. Kavya GSTIN, HSN/SAC and GST rates were left unset. GSTR-8 filing and section 9(5) services are not implemented. [Testing](TESTING.md#gst-compliance-flow)

Local MySQL `clapp` operational data was cleared on 2026-12-24. Business types, categories, brands, roles, permissions, role grants, Flyway history and sequence rows were kept. Users, businesses, stores, catalog records, orders, customers, memberships, audit rows and uploaded images were removed. Thorough Test Business accounts are gone. A local system admin was then created as `admin@clapp.local` with the `SYSTEM_ADMIN` role. Login and `/api/me/context` returned unrestricted access. Kavya Retail Business and store Kavya were then set up with 77 products, 6 boutique services, lots, and uploaded images. Rerunning the local setup left those counts unchanged.

Cash-first role grants are aligned in `RbacSeedData` and applied on backend startup. Cashier now has POS service and inventory reads, and no longer has refund or invoice create. Business owner can open Promotions. Store manager can add products and set a first lot price. `STORE_ADMIN` is seeded and requires an assigned store. Live Thorough Test Business context, denial probes and local Chrome checks matched the new grants. `thorough.store_admin@clapp.test` is still unprovisioned. Restart the backend so alignment runs. [Testing](TESTING.md#cash-first-role-grant-alignment)

Live RBAC review listed 206 permissions and 36 roles. Live grants match `RbacSeedData`. STORE_ADMIN is absent. Cashier lacks `store_service.read` and `inventory.read`. Store owner holds catalog delete, store delete and coupon writes that business owner lacks. Cashier still has `payment.refund` and `invoice.create`. [Testing](TESTING.md#permission-catalog-and-role-scope-review)

Durable audit now records authentication, permission and scope denials, and mutating API actions in `audit_event`. `GET /api/audit-events` returns those rows to accounts with `user.read`. `/audit-events` lists them. Live Thorough Test Business checks recorded login success and failure, logout, customer create, lot price update, cashier order, cash, completion, invoice generate, permission denials and store-scope denials. Cashier lot BLOCK, UNBLOCK and SOLD rows for order 40 stored `performedBy` 214. Request bodies are not stored. STORE_ADMIN remains unseeded. Deploy the backend so Flyway can apply V39. [Testing](TESTING.md#dashboard-audit-view)

Live role validation on Thorough Test Business covered business owner, business admin, store owner, store manager, cashier and business manager. STORE_ADMIN is not a seeded role. Permission denials, store scope and a cashier cash sale matched the seed. That pass found the earlier audit gaps that the durable log now covers. [Testing](TESTING.md#role-permission-and-audit-validation)

Catalog products, catalog services and product lots can store an optional MRP. Product and service lists, store offerings, Product Details and POS show selling price, MRP and a discount percent when selling is below MRP. Lot MRP overrides catalog MRP when the resolved selling price comes from that lot. Checkout still uses the current selling price. Local Chrome on Kavya Traders verified catalog product and service MRP, lot MRP on Bangles, and the 25% offering and POS display. Store-offered services were empty on that store. Deploy the backend before or with the dashboard. [Testing](TESTING.md#catalog-and-lot-mrp)

The dashboard sidebar shows a menu item only when the signed-in account can open that route. Local Chrome on Kavya Traders hid Business Types, Access Privileges and Promotions, and direct visits to those routes showed Access Denied. Packages remained visible and opened. [Testing](TESTING.md#sidebar-permission-visibility)

Manage Products and Manage Services now preselect the business types of the stores assigned to the signed-in user. Defaults use every assigned store in the active business. Add Product and Add Service start with those same types. Edit keeps the record’s saved types. Clear all filters still empties the business-type filter. Local Chrome on Kavya Traders showed Retail Store from the sole assigned store. A live account with stores of different types was not available. [Testing](TESTING.md#assigned-store-business-type-defaults)

Catalog multi-select is implemented on Manage Products and Manage Services. Products accept multiple business types, categories and brands. Services accept multiple business types and categories. V37 stores the extra assignments and keeps the original foreign keys as the primary values. Local Chrome on Kavya Traders verified create, edit, list display and OR/AND filters. Delete stayed unavailable, so `MultiSelect Verify Product` and `MultiSelect Verify Service` remain inactive in that catalog. Deploy the backend before or with the dashboard. [Testing](TESTING.md#catalog-multi-select)

Codex fixed the [store edit route](TESTING.md#store-edit-route). Dashboard tests, typecheck, lint and build passed. Local Chrome confirmed the prefilled edit route for store 953 against its detail page. No save performed.

Codex implemented [POS session recovery](TESTING.md#pos-session-recovery). Local Chrome later switched Kavya to temporary store 53 during cart, billing and unpaid cash, then restored the Kavya sale. Isolated store-deactivation was not repeated.

Codex verified [POS store switching](TESTING.md#pos-store-switch-after-deactivation). Unsaved cart and billing input disappear without a draft. Placed orders remain recoverable through Orders with fresh cash entry. The isolated fixture now has two paid orders awaiting fulfillment. See GAP_ANALYSIS.md.

Codex verified [POS sale interruption and recovery](TESTING.md#pos-sale-interruption-and-recovery). Cart, billing input and pending tender survived reactivation in the same workspace. The isolated fixture retains one paid order awaiting fulfillment. No application edits.

Codex verified [signed-in store deactivation and restoration](TESTING.md#signed-in-store-status-changes) in Chrome. Both the retained selection and an explicit switch survived reactivation. No application edits.

Codex completed the DEV-002 [workspace query regression](TESTING.md#workspace-query-regression). All 30 focused backend tests passed.

## Workspace business and store names

Codex confirmed the single-store header in the local Chrome business owner session. [Local verification](TESTING.md#local-workspace-header-verification)

Codex completed the [workspace switcher](TESTING.md#workspace-switcher). Deploy the backend before or with the dashboard. A sole active store is selected and displayed directly. If the current store becomes inactive, switching to another store requires an explicit action. No migration required.

## Dual membership remediation

Codex verified the [V35 read-only preflight](V35_GRANT_PREFLIGHT.sql) against an isolated Flyway upgrade. All ten grant and membership pairs matched. Run on a current V35 snapshot before rollout and retain the output for [V36 reconciliation](V36_GRANT_REVIEW.md).

Codex completed the [archived grant report](V36_GRANT_REVIEW.md) for local development and the synthetic fixture. No local archived grants. The fixture has two inventory decisions and two denied booking grants. Production review needs a verified snapshot or read-only query output. No grants changed.

Codex completed the [populated V35 upgrade](TESTING.md#populated-v35-upgrade). Single membership grants survived, multi-membership grants require explicit reassignment, and denials followed all existing memberships. Review archived ambiguous grants before rollout.

Codex completed the [write regression](TESTING.md#dual-membership-writes) and [live V36 read and browser regression](TESTING.md#live-dual-membership-regression) in both role directions. All 240 write attempts and 108 protected reads matched expectations. Browser switching, restricted links and no active workspace passed.

## Dual membership verification

Codex confirmed a cross-business authorization failure in the isolated backend. See TESTING.md. Prioritize enforcing target business ownership, avoiding combined permissions when no workspace is selected, and deciding how existing account-wide overrides should migrate. No runtime changes in this verification.

## Workspace isolation

Completed single-membership verification. See TESTING.md for role coverage, direct links and live cashier reassignment. No application changes.

## Status and permission regression

Completed by Codex. Corrected Orders completion, package status toggle and Store Details permission checks. The expanded order rerun resolved three initial test misses. [Three-role results](TESTING.md#three-role-operational-restrictions) include 351 blocked API attempts and 753 browser results after combining reruns. Local CSV evidence is in ClappN/target.

## Dashboard status controls

Completed by Codex. Shared dashboard controls in `src/common/useWriteAccess.ts` and `src/components/shell/WorkspaceNotice.tsx` use inactive IDs and employee status from the backend me context. Booking staff checks use scoped availability endpoints. Deploy the backend with the dashboard. [Verification](TESTING.md#dashboard-status-controls)

## Operational status checks

Completed by Codex. Server write checks cover the selected workspace and target business or store. Booking staff use employee membership IDs. Active, suspended, inactive and restored access were exercised on local Java and isolated MySQL. No dashboard or schema changes. [Verification and exceptions](TESTING.md#operational-status-checks)

## Inactive store sales

POS checks scoped store availability on entry, focus and every ten seconds while visible. Store sales require status 1. Order writes check the store under a shared database lock. Gateway initiation checks before starting a payment. Historical reads, cancellation and settlement callbacks remain available. [Verification](TESTING.md#inactive-store-sales)

## Thermal receipt allocation

V35 records the bill discount share on order and invoice items. Both thermal widths use checkout's line calculation for the combined discount, included bill share, GST and payable. Older rows use proportional allocation and cannot recover every historical combination of stacked discounts. [Verification](TESTING.md#thermal-receipt-allocation)

## Checkout cart items

CheckoutItems lists quantity, unit price, allocated discount, GST and payable under Customer details. Cash checkout remains on the right. Back to cart edits items. [Verification](TESTING.md#checkout-cart-items)

## Cart panel checkout and Orders

On Proceed to Payment, POSPage_refactored hides the catalog and replaces it with Customer details on the left. Cash checkout replaces the cart on the right. The tabs stay visible. Mobile stacks customer details above payment. Back to cart restores the catalog and in-progress cart. Done returns a fresh sale to an empty cart. The Orders page uses compact rows and status filters. Expand a paid, completed order to print its PDF. A missing invoice requires an explicit Generate & print action and invoice.create. [Verification](TESTING.md#orders-and-cart-panel)

## Direct cash receipt printing

After Record cash, PaidOrderReceipt reads the paid order for 58 mm or 80 mm printing without completing the order or creating an invoice. Requires order.read, payment.read and invoice.read. V34 stores the original tender in payment_info.cash_received_minor. Cash change uses the saved tender minus the recorded payment. Older payments with no tender omit these fields. [Verification](TESTING.md#direct-cash-receipts)

## Thermal receipts

Order Details → Invoice → Paper supports 58 mm and 80 mm, defaulting to 80 mm and remembering the choice locally. ThermalReceipt uses the current order store name, authorized store contacts, saved invoice billing and GST, and recorded payment. The standard invoice download is unchanged. [Verification](TESTING.md#thermal-receipts)

## POS billing history and receipts

V33 stores sale-time billing details for new POS cash orders and their invoices. The dashboard uses billingCustomer. Customer contacts require customer.read. Prior sales use the recorded ID or Guest Customer. Print receipt is on the live Order Details Invoice tab. The mock Store Sales action remains separate. [Verification](TESTING.md#pos-billing-snapshots)

## Inline POS checkout

The active POS workspace replaces the cart with cash checkout. Blank details allow guest orders. Selecting or creating a customer binds the customer ID to the sale. Lookup covers active and VIP customers in the selected store. [Testing](TESTING.md#inline-pos-checkout)

## One GST mode per POS line

Chrome and isolated MySQL V32 verified mutually exclusive GST modes, including split CGST and SGST under both included and extra pricing. Both discounted mixed checkouts matched the invoice API, Invoice tab and PDF. [Testing](TESTING.md#one-gst-mode-per-pos-line)

## Saved POS draft coupons

Drafts retain codes entered through the cart or payment dialog. The draft estimate uses saved quantities, GST and manual discounts. Proceed to Payment requests a fresh server quote for the restored code and current automatic promotions. Chrome and isolated MySQL V32 verified both the changed-promotion and paused-coupon paths. [Testing](TESTING.md#saved-pos-draft-coupons)

## Saved POS draft pricing

The Drafts tab shows subtotal, discounts, included and extra GST, and estimated payable from the same calculation as the cart. Chrome on isolated MySQL V32 verified that the ₹359.10 draft and two mixed product-and-service drafts at ₹881.68 and ₹1,401.35 matched their resumed server checkout and saved orders. [Testing](TESTING.md#saved-pos-draft-pricing)

## POS and invoice currency

The active POS uses the same INR formatter as the invoice screens, including the Revenue and Average Order Value cards. Generated invoice PDFs identify the currency as INR. [Testing](TESTING.md#pos-and-invoice-currency)

## POS discount dialog GST estimate

The item and bill discount dialog uses the same GST estimator as the cart. Chrome and isolated MySQL V32 verified the 359.10 payable from the discount dialog through cash checkout, the saved order and the invoice API, tab, and PDF. [Testing](TESTING.md#pos-discount-dialog-gst-estimate)

## POS item GST and payable estimates

The live POS cart shows the GST rate, included or extra tax amount, and estimated payable beside each item. The estimate updates with quantity, GST, and entered discounts. Proceed to Payment uses the server quote with eligible promotions. [Testing](TESTING.md#pos-item-gst-and-payable-estimates)

## Flyway V31 checksum mismatch

The local backend starts on `clapp` after restoring the applied V31 checksum and moving refresh-token account binding into V32. The IDE restart applied V32 through Flyway, and an independent startup validated all migrations and reported healthy. No Flyway repair was used. [Testing](TESTING.md#flyway-v31-checksum-mismatch)

The production-copy verification is blocked pending a backup or an isolated restore. The user confirmed no backup is available, and the local MySQL server exposes only the already-upgraded development `clapp` schema. Production GST and invoice preservation remains unverified.

## POS payment preview breakdown

Codex updated Proceed to Payment to load the server subtotal, included and extra GST, per-item GST, and payable automatically. Chrome verified a stocked $120 item with $9.91 included GST and $0.00 extra GST, then placed the order at $120.00 before enabling cash entry. [Testing](TESTING.md#pos-payment-preview-breakdown)

## Immediate account and session revocation

Codex completed backend account and session enforcement with Flyway V31. Account disabling, administrator revocation, logout and password changes invalidate access and refresh tokens. Account edits preserve verification, lock and expiry flags. Chrome verified sign-out from an open Employees screen. The isolated V30 upgrade preserved valid legacy refresh tokens for renewal; legacy access tokens require renewal. [Testing](TESTING.md#immediate-account-and-session-revocation)

## Account disabling and active-session revocation

Codex verified a security gap on isolated MySQL V30. Account disabling blocked new login but existing access tokens and refresh tokens remained usable, including protected tenant reads. Administrative refresh-token revocation blocked all tested refresh tokens, while issued access tokens continued working and dashboard polling retained access. The browser signed out on its next forced renewal, yet the old access token still worked. The account enable/disable update also reset unrelated account flags. Follow-up is immediate account-status enforcement and server-side access-session revocation. [Testing](TESTING.md#account-disabling-and-active-session-revocation)

## No-active-business dashboard

Codex completed the personal-account-only dashboard for employees without active business memberships. Overview metric reads and workspace store name loading now follow their actual read permissions. Chrome verified all six membership lifecycle changes with isolated MySQL V30, including the empty dashboard after suspension, deactivation and removal, automatic restoration, and reload without any tenant API requests. [Testing](TESTING.md#no-active-business-dashboard)

## Active-session employee lifecycle verification

Codex verified six lifecycle changes in Chrome with isolated MySQL V30. Suspending one membership moved the employee to their remaining business. Suspending, deactivating or removing the final active membership cleared all membership-derived roles, grants and workspace choices while preserving the personal account session. Reactivation restored access automatically. The empty dashboard still attempts two unauthorized reads, which the backend rejects. [Testing](TESTING.md#active-session-employee-lifecycle-verification)

## Active-session permission and workspace synchronization

Codex implemented foreground ten-second context checks, focus and visibility refresh, and refresh after access denial. Invalid store recovery resolves and applies an accessible workspace before refreshing the route contents. Role grants, navigation, and loaded screen data now follow the resolved context without signing out. The local isolated Chrome scenario verified downgrade, revoked store recovery and promotion with the original token. [Testing](TESTING.md#active-session-permission-and-workspace-synchronization)

## Already signed-in employee role and store changes

Codex verified the existing session against isolated MySQL V30 without changing its access token. Backend permission and store checks took effect on the next request. The dashboard retained its previous permission and store choices until a context refresh. Profile refresh updated the role when the active store remained valid, but could not recover a revoked active store. Reload recovered Beta and the same session. Follow-up is automatic context synchronization and invalid-workspace recovery while signed in. [Testing](TESTING.md#already-signed-in-employee-role-and-store-changes)

## Employee role transitions and access

Codex completed the role-transition verification in Chrome on isolated MySQL V30. A platform administrator edited the same employee through Business Admin, Store Manager, Business Manager, Cashier, and Business Admin again. All 125 browser screen observations matched role and scope expectations. Restoring the original role and business-wide assignment restored the exact original grants. [Testing](TESTING.md#employee-role-transitions-and-access)

## Required stores for Store Managers and Cashiers

Codex completed the role-specific store assignment rule. Both roles require an explicit store in Employee and Membership writes. The edit form disables Business-wide and explains the requirement, including validation of an empty selection. Chrome and isolated MySQL V30 verified both roles, successful saves, list filters and the retained Business Owner option. [Testing](TESTING.md#required-stores-for-store-managers-and-cashiers)

## Store Manager and Cashier assignment access

Codex verified both seeded roles in Chrome against the local backend and an isolated MySQL V30 schema. Selected stores granted Alpha and Beta. Business-wide cleared their store access while preserving the role's screen permissions. Restoring Selected stores recovered both stores. The 106 screen observations matched the current grants and workspace rules. [Testing](TESTING.md#store-manager-and-cashier-assignment-access)

## Edited employee sign-in and workspace access

Codex verified the seeded Business Owner employee after three edits in the Employees form. Fresh sign-ins exposed Alpha and Beta, then Alpha, Beta and Gamma, then Alpha and Beta again. The foreign business and its store were denied throughout. All 55 browser screen checks matched the expected scope and role grants. [Testing](TESTING.md#edited-employee-sign-in-and-workspace-access)

## Employees multi-store edit form

Codex completed and verified the store checklist and Business-wide option in Chrome with a fresh isolated MySQL V30 schema. A business owner saved two stores from a store-specific workspace and then restored business-wide scope through the same form. List labels, role preservation, store filters, workspace scoping, and the second business passed. [Testing](TESTING.md#employees-multi-store-edit-form)

## Employees role and store assignment changes

Owner is Codex. Completed with 16 Chrome row-set checks against the local backend and isolated MySQL V30. Employee edits preserve assignment sets outside the edited field. Employee rows display role and store assignments. Membership updates preserve omitted sets and accept an explicit empty store set to restore business-wide scope. Both store workspaces and a second business passed. [Testing](TESTING.md#employees-role-and-store-assignment-changes)

## Employees search and assignment filters

Owner: Codex. Verified with Chrome and isolated MySQL V30. Employee list results now support filtering by multiple roles, scoped store assignments and business-wide membership. Search and Clear filters passed, including a switch between businesses. [Testing](TESTING.md)

## Employees count and rows

The Employees page now starts from the API-scoped employee rows. It previously initialized an additional exact-match store filter from the workspace, hiding business-wide memberships and memberships whose representative store ID differed from the selected assignment. The optional page filters start clear, and an empty filtered list offers a reset. Regression coverage exercises both membership shapes and filter reset. Local Chrome verification with isolated MySQL V30 passed all six business/store workspace checks, including an A2 employee with representative store A1. [Testing](TESTING.md)

## Production-safe Flyway lifecycle and schema design

Owner: Codex. Completed. Enforced validation and explicit provisioning, added the V1–V30 checksum test and V30 schema alignment, and fixed a production profile startup blocker. Verified two isolated upgrades, production readiness and 30 focused tests. The development backend automatically applied V30; all nine pre-existing data table fingerprints match V29. Actual production remains untested. [Testing](TESTING.md)

## Existing local clapp database V29 startup verification

Owner: Codex. Completed on the existing local clapp database at port 3306. Actual startup log records V26 to V29 applied successfully without checksum repair at 13:36:55–56. All source and live history checksums match. The secondary startup on port 19091 used Flyway, Hibernate validation, read-only pool and disabled seeding; health UP and database UP. All ten before/after table fingerprints matched including nine orders, 25 order items, four pre-V29 invoices and eight invoice lines. There are eight legacy order GST/split-rate records but no positive-tax or new-format GST invoice snapshots. Original backend port 9090 remains healthy. The migration predated this session, so actual data equality was checked across validation startup; isolated pre-/post-migration data preservation was independently verified earlier. [Testing](TESTING.md)

## Flyway V26 startup checksum repair by forward migration

Owner: Codex. Completed source correction and isolated upgrade verification. User reported V26 applied 1390778790 and local 768943116. Exact checksum confirmed for original V26 before appended split fields; restored the original and added V29 with independent conditional CGST/SGST invoice columns. Two original-V26 test schemas upgraded and preserved invoice history (one already had CGST column), and backend startup at V29 passed Flyway and Hibernate validation plus permission denial smoke. The actual local clapp database was not modified. [Testing](TESTING.md)


## Manual discount role and workspace permission matrix

Owner: Codex. Completed and verified. Fixed a cross-business gap allowing order.create from A to combine with order.discount in B when A headers or no headers were supplied. Manual preview now requires order.create or coupon.read in the target business and manual placement requires target order.create, both with target order.discount. Final isolated matrix passed 99 API assertions and 45 browser control assertions for default and custom role grants, explicit denials, preview-only permissions, store assignments, dual-business memberships, legacy claimed discounts, and cash-order update protection. Denied calls left stock and orders unchanged. All 105 focused backend tests passed. [Testing](TESTING.md)

## Manual product and bill discounts with mixed GST

Owner: Codex. Completed and locally verified. Owner approved order.discount and manual discounts after eligible promotions, before GST. POS and server share the explicit fixed/percentage request contract and server-calculated rounded amounts. The ungranted cashier received 403 for preview and placement; a test-only grant permitted both mixed orders. First order payable 881.68 with 86.20 discount, 28.52 included and 93.88 extra GST. Stacked order payable 1,268.68 with 230.62 discount, 44.71 included and 50.30 extra GST. Cash, inventory, saved line and bill types, invoice API, invoice tab and extracted PDF reconciled. Promotion-only usage and FEFO regression also passed. Backend 84 and dashboard 48 tests, lint, typecheck and build passed. [Testing](TESTING.md)

## Mixed product and service GST checkout

Owner: Codex. Completed and verified on fresh MySQL V28 and Chrome. Two mixed orders with colliding product/service offering IDs confirmed product-only coupon and automatic bill allocation, distinct GST defaults and per-cart overrides, cash receipt, inventory, invoice API, invoice tab and PDF. First order payable 1,791.44 with 63.09 included and 183.44 extra; second payable 1,253.35 with 26.80 included and 105.35 extra. V28 snapshots item type and name for invoice identification, both POS selectors use type plus ID, and the invoice tab displays GST breakdown. All 81 targeted backend and 47 dashboard tests, lint, typecheck and build passed. [Testing](TESTING.md)

## Catalog GST defaults and POS prefill

Owner: Codex. Completed and locally verified. Manage Products and Manage Services share GST configuration fields and previews. V27 persists treatment and rates in the master catalog, scoped offerings expose them, and POS preloads them with editable per-line controls. Owner browser saves, cashier product override, service default checkout with test-only store_service.read, cash, stock, invoice API and PDF all passed against fresh MySQL V27. The product order totaled 1,802.46 with 274.96 extra GST; the service totaled 299.00 with 45.61 included GST. Backend 85 focused tests and dashboard 47 tests, lint, typecheck and build passed. [Testing](TESTING.md)

## POS GST valuation and invoices verified

Owner: Codex. Restored per-line GST mode and rate selection with IGST or a CGST and SGST/UTGST split. Shared backend valuation uses sale-time discounts and extracts included tax using Rule 35. V26 stores invoice GST snapshots. Chrome and the local backend on fresh MySQL V26 verified split GST extra of 274.96 and a 1,802.46 payable, included IGST of 85.81 within a 562.50 payable, and both invoice PDFs. [Testing](TESTING.md) POS rates and component selection are entered by an order-authorized operator; automatic classification and statutory invoice completeness are outside this slice.

## POS price rollover and checkout totals verified

Owner: Codex. POS reloads prices after order placement, carries cart coupons to payment, and uses the same calculated discounts in line amounts and cart totals. The active cash checkout no longer adds a hard-coded GST estimate to cart rows. A production tax contract remains separate. Fresh isolated MySQL V25 and Chrome verified FEFO pricing 525 → 575 → 625, including the last switch without a page reload. The 575 sale saved 1,725 subtotal, 197.50 discount and 1,527.50 payable. Stock reconciled to 13 total, 7 available, 6 sold and zero blocked. [Testing](TESTING.md)

## FEFO priced-lot selection and lot creation

Owner: Codex. Price resolution now skips unpriced available lots before falling back to the business catalog amount. Allocation remains FEFO. Manage Lots accepts an optional initial selling price for users with pricing.create, separately from purchase cost. Backend saves it against the generated lot ID in the lot creation transaction. Chrome and the local backend on fresh MySQL V25 verified the Add Lot form, catalog and checkout pricing, and rollback of stock and lot creation for an invalid selling price. [Testing](TESTING.md)

## Existing lot linkage audit

Owner: Codex. Audited 85 existing isolated MySQL schemas using read-only queries and checked the repository's historical dump. The only mismatches were two copies of the deliberate cross-business `MISLINKED-LEGACY` fixture. The dump's single lot links to its own store and offering. None of these rows had evidence warranting relinking. A read-only audit of the configured local development database found 33 lots, all linked to existing offerings at the correct store. In fresh isolated MySQL V25, a fixture with a known destination was repaired transactionally, and the local backend confirmed 8 total units, 6 available, 2 sold and a selling price of 630. No development rows were changed. [Testing](TESTING.md)

## Store offering price and lot linkage verified

Owner: Codex. Found missing offering-store validation on lot creation and an offering price-history endpoint that treated the offering ID as a lot ID. Added exact store-offering lot queries, strict price identity, history timestamps, read-only versus write controls, and explicit selling-price source labels. Chrome and fresh isolated MySQL V25 verified separate offering and lot IDs, wrong-store rejection, catalog fallback 499, initial lot price 525, replacement 575, and recovery of an unpriced offering by setting 321. Read-only pricing permissions and live orders and reviews passed. [Testing](TESTING.md) Orders and reviews remain on the same Product Details page.

## Product Details live sections and scope verified

Owner: Codex. Removed mock sellers, order history and reviews. Seller data uses the scoped store read API. Product history uses the offering and stored allocation identity, excludes unrelated service lines, and requires both order and offering read grants. V25 introduces offering-specific review storage; review reads use the offering read grant. Fresh isolated MySQL V25 and Chrome verified six profiles: Business Owner, Assistant Manager with seller/order denies, Business Admin without offering read, Store Manager without store read, Business Manager without order read, and System Admin selecting Business B. Product order totals excluded the same-ID service, seller and order permissions were independent, ratings used stored reviews, and workspace misalignment returned HTTP 403 and cleared the detail. Review submission is a separate workflow. Next, verify the review submission and moderation requirements or continue Offer Management custom writes. [Testing](TESTING.md)

## Catalog direct Add and mobile create/edit regression verified

Owner: Codex. Both offering list Add buttons now seed the form from the active workspace when no deep link is present. Chrome at 1440×900 verified the direct buttons, all eight create/edit previews, an uploaded thumbnail and offering-only detail access on isolated MySQL V24. Both offering create API responses were HTTP 201. All observed catalog and lookup responses succeeded except the intentional missing-product request (HTTP 400). The styled 390×844 run repeated all eight write flows, previews and the detail checks with hit-tested Add/Edit/Save controls and drawer logout. The offering pages default to cards on narrow screens. The initial mobile harness launched Vite with the backend working directory, so Tailwind omitted utilities; running it from the dashboard directory resolved that test issue. Lint, typecheck, 43 tests and production build passed. Next, replace remaining Product Details seller, order and review sample data with scoped live data. [Testing](TESTING.md)

## Catalog forms and Store Offered Product details verified

Product, service, store-offered product and store-offered service create/edit forms now share a live preview. Product creation exposes catalog price and failed writes keep the draft open. Product Details uses the offering read grant, renders saved offering images with authenticated requests, and provides a stable link back to the list. Chrome verified all four create/edit flows, preview values, thumbnail upload and display, offering-only access, and missing-product recovery against isolated MySQL V24. Seller, order and review samples in Product Details remain a separate integration task. [Testing](TESTING.md)

## Coupon management custom writes verified

Chrome verified create, edit, activate and pause with isolated MySQL V24. Creating saves a draft. The reused form submits API-compatible benefit types and partial edits preserve targets. Five custom profiles verified the existing screen role gate and independent API permissions. Next, verify Offer Management writes with custom permissions. [Testing](TESTING.md)

## Promotion redemption accounting and cancellation verified

Each applied promotion now records its actual accepted line or bill contribution. Lower discount claims are attributed in promotion application order within the corresponding entitlement. Cancellation reverses redemption usage and amounts transactionally while retaining audit rows; repeated cancellation, paid-order reversal and cross-business cancellation cannot reverse usage. Migration V24 backfills cancelled historical redemptions and rebuilds active counters while preserving original recorded amounts. Isolated MySQL verified exact coupon/cart attribution, both usage caps, lower claims, cancellations, legacy backfill and browser cash checkout. Next, verify coupon management create/edit/activation and custom permission combinations. [Testing](TESTING.md)

## FEFO promotion preview and checkout totals verified

Promotion preview now resolves the live FEFO price, obtains the actual business and actor from the scoped store/session, and supports checkout users with `order.create`. POS applies server preview quantities and discounts, and stale price/total claims return a confirmation rather than silently applying a different payable. Isolated MySQL and Chrome verified coupon plus automatic promotion, rollover, fallback, cancellation, cash receipt and PDF invoice. The checkout math passed. A separate accounting defect remains: redemption reporting splits the combined discount evenly between promotions, and cancellation leaves redemption usage recorded. Next, reconcile promotion-specific redemption amounts and cancellation behavior. [Testing](TESTING.md)

## Catalog and checkout FEFO pricing verified

The owner approved the next available FEFO lot selling price for the entire order line, using the business catalog amount when that lot has no price. Catalog, product detail and checkout now share that resolution and stock allocation uses the same ordered lot query. Isolated MySQL reproduced a cross-business numeric ID collision and verified its correction. The five catalog routes agreed at 525, 575 and 499 as availability changed, checkout saved a six-unit cross-lot order at 3,150, and browser POS completed a 575 sale and downloaded its invoice. Business B also passed checkout using distinct offering and legacy master IDs. Next, verify promotion preview and saved checkout totals with FEFO prices. [Testing](TESTING.md)

## Product Details lot pricing and custom grants verified

Product Details now has a reusable selling-price control for each lot, gated by `pricing.read`, `pricing.create` and `pricing.update`. The backend separates initial price creation from versioned updates, uses the actual locked lot ID, enforces the current price version and reads immediately with fractional-second validity. Chrome verified four custom profiles and nine denied API requests. MySQL confirmed the original 525 price closed and the replacement 575 price current for a lot whose ID differs from its offering ID. Next, verify catalog and checkout price precedence when offering and lot IDs differ under DEV-006. [Testing](TESTING.md)

## Manage Lots inventory reconciliation verified

Manual lot quantity edits now adjust aggregate total and available stock by the signed difference. Deletion subtracts the quantity of an unused lot. Both write inventory adjustment records in the same transaction and lock the lot and aggregate inventory rows during mutations. Lot edits retain transaction-owned sold and blocked counts, and deletion rejects lots with reservations, sales or transaction history. Chrome verified the four custom permission profiles and nine direct denied API calls. Isolated MySQL confirmed 7 → 19 → 22 → 16 → 16 → 7 and the corresponding audit quantities. Next, verify Product Details write actions and custom grants, including lot-price changes. [Testing](TESTING.md)

## Manage Lots custom grants verified, inventory reconciliation open

Chrome verified create, edit and delete with four custom profiles. All nine direct denied writes returned HTTP 403, and the product deep link reloaded the retained lot. Fixed the always-on controls, numeric/string offering IDs, optional expiry and edit form defaults. The isolated database exposed an aggregate inventory discrepancy: a 12-unit lot was successfully deleted, but total inventory remained 19 instead of returning to 7. Next, reconcile manual lot edits/deletes with aggregate inventory under DEV-006 and rerun the permission and stock checks. [Testing](TESTING.md)

## Store Details write actions and custom grants verified

Store Details now gates order cancellation on `order.update` and appointment completion and cancellation on `booking.update`. Chrome verified the effective grants and controls for three custom profiles, and MySQL confirmed the saved statuses. Next, verify Manage Lots write actions with custom grants. [Testing](TESTING.md)

## Stores write actions and custom grants verified

Chrome verified create, edit, and delete with four permission combinations. Store creation uses the authorized business entity loaded from the database, and the edit form omits blank galleries. Next, verify Store Details write actions. [Testing](TESTING.md)

## Manage Services write actions and custom grants verified

Manage Services now calls the backend's scoped soft-delete operation through a route guarded by `service.delete`. Chrome verified create, edit, and delete with four custom grant combinations on isolated MySQL V23. Next, verify Store Details and Stores write workflows. [Testing](TESTING.md)

## Manage Products write actions and custom grants verified

Create, edit, and delete passed in Chrome with four custom permission combinations. Manage Products now filters out soft-deleted catalog entries. Next, verify Manage Services write actions. [Testing](TESTING.md)

## Store Offered Services write actions and custom grants verified

Chrome verified create, edit, and single-item delete with custom permissions on isolated MySQL V23. A deny overrode an explicit allow, and the dashboard matched each account's effective grants. Next, verify Manage Products write actions. [Testing](TESTING.md)

## Store Offered Products write actions and custom grants verified

Chrome verified create, edit, and single-item delete across four overridden seeded accounts. Effective grants matched the actions shown, including a deny overriding an explicit allow. Next, verify the corresponding Store Offered Services actions. [Testing](TESTING.md)

## Full role-by-screen regression passed

Chrome reran 35 seeded roles across all 26 active route templates on isolated MySQL V23. All 910 route guard outcomes matched. The customer order scope denial and missing invoice responses matched the fixture. Next, verify workflow actions and custom permission combinations beyond the seeded route matrix. [Testing](TESTING.md)

## Store offering create and edit workflows repaired

Store Details opens the existing offering forms with the selected store and business. Both forms identify the required base catalog item and omit empty JSON galleries. Add/edit actions follow their grants. Chrome verified creation and editing for both offerings under Business Owner on isolated MySQL V23. Next, rerun the full role-by-screen regression matrix. [Testing](TESTING.md)

## Customer Order Details denial verified

The original order fixture has no linked customer. A second order linked to the customer record with the signed-in account's email also returned 403 because the detail endpoint checks store scope. The business owner opened both orders. Order Details now shows a shared unavailable state for denied and missing orders. Customer self-service order access remains a separate authorization decision. Next, rerun the role-by-screen regression matrix. [Testing](TESTING.md)

## Manage Services category reads aligned with permissions

The category filter and form share choices derived from the directory or the visible service records, depending on access. Chrome verified the filter for all seven permitted roles. Next, review the Customer denial on Order Details against the fixture's ownership and the screen's denial handling. [Testing](TESTING.md)

## User Role Permissions route aligned with directory grants

The route and sidebar require `user.read` and `user.permissions`. The screen provides a role preview. The former Save request targeted a profile endpoint that ignores assignment fields and resets verification. Assignment editing remains pending a scoped contract. Chrome verified all six previously admitted roles. Next, investigate the supporting 403 on Manage Services. [Testing](TESTING.md)

## Store Offered Services actions aligned with permissions

Add, Edit, Delete, and bulk selection follow the existing grants. Chrome verified both views and all available forms for seven permitted seeded roles. The run did not submit writes. Next, trace the role and permissions directory 403s on User Role Permissions. [Testing](TESTING.md)

## Store Offered Services directory reads aligned with permissions

The list and add/edit form share the scoped business picker. Chrome verified the business and store filters and loaded the seeded service for all seven permitted roles. The form and row actions were outside the browser run. Next, check Store Offered Services action visibility and form access. [Testing](TESTING.md)

## Product Details route and lot reads aligned with permissions

Product Details requires catalog and store offering read access. Lots and stock are available with `inventory.read`, and the inactive Price History shortcut was removed. Chrome verified 12 admitted roles and two route denials without failed API requests. Next, trace the dependent directory 403s on Store Offered Services. [Testing](TESTING.md)

## Employee Management directory reads aligned with permissions

Employee Management requests role names only with `user.permissions` and uses listed employee role IDs as filter options otherwise. The unused permissions request was removed. Add Employee opens with permission-aware assignment choices. Chrome passed all eight permitted seeded role cases. Next, trace the dependent 403s on Product Details. [Testing](TESTING.md)

## Manage Lots business and store reads aligned with permissions

Manage Lots shares the scoped business picker with Store Offered Products. Inventory Manager can select an offered product directly because that role has lot and offering access without store-directory access. Chrome verified the seeded lot for all eight permitted roles. Write actions were outside this run. Next, trace the dependent roles and permissions requests on Employee Management. [Testing](TESTING.md)

## Store Details supporting reads aligned with permissions

Store Details checks the grant for each live tab and the metrics panel before fetching data. The overview omits restricted summaries. Chrome verified all seven live tab visibility rules and the metrics rule for 12 permitted seeded roles. The run opened permitted tabs without submitting writes. Next, trace the dependent 403s on Manage Lots. [Testing](TESTING.md)

## Manage Products directory requests aligned with permissions

The page checks access before requesting category and brand directories and uses metadata from catalog products for filters when directory access is unavailable. Chrome verified page entry and both filters for all 14 permitted seeded roles. Next, trace the dependent 403s on Store Details. [Testing](TESTING.md)

## Store Offered Products actions aligned with permissions

Table and grid actions now honor create, update, and delete grants independently. Manage Lots follows the active route rule, including for Assistant Manager. Add and edit load supporting lists only when permitted, and the inactive Price History shortcut was removed. Chrome passed 12 role cases on isolated MySQL V23. The run checked control visibility and form opening without submitting changes. Next, investigate dependent 403s on Manage Products. [Testing](TESTING.md)

## Store Offered Products supporting reads aligned with permissions

The business filter and form can use business names from scoped stores. The lot aggregate request requires `inventory.read`. Chrome verified the seeded offering and expected requests for all 12 permitted roles. Row actions and form submissions were outside this entry check. The existing row actions still need a permission review. Next, review those actions and their supporting reads before extending the screen matrix. [Testing](TESTING.md)

## Stores supporting reads aligned with permissions

Stores uses business names from the scoped store response for grouping and filtering. The business directory request requires `business.read`. Chrome verified the Stores list for 12 roles and closed the remaining Sales Associate and Customer POS entry checks. Next, trace the dependent 403 responses on Store Offered Products. [Testing](TESTING.md)

## POS supporting reads aligned with permissions

The dashboard checks the product, service, and inventory read permissions before requesting those resources from POS. The same inventory check applies after order placement. Chrome verified cashier cash checkout and the business owner's authorized reads on isolated MySQL V23. Sales Associate and Customer POS cases still need a browser rerun. Next, trace and fix the denied supporting requests on the Stores list. [Testing](TESTING.md)

## Sidebar links aligned with route access

All 10 previously visible denied links are hidden. Chrome verified direct denial and a permitted Orders link for each of the seven affected roles. Next, review the dependent API requests that return 403 on otherwise permitted screens, starting with cashier POS. [Testing](TESTING.md)

## Order Details session loss fixed

Removed the inactive payment-info request on entry. All 12 affected roles could open Order Details and then Profile in the browser. Next, reconcile sidebar visibility with route access for the 10 observed denied links. [Testing](TESTING.md)

## Dashboard role-by-screen verification completed

Tested 35 seeded roles on 26 active route templates in Chrome against the local backend. The matrix found an order-details session loss, sidebar links to denied routes, and permission-denied dependent requests on rendered screens. Next, fix the order-details call to the inactive payment-info endpoint and rerun the affected role cases. [Testing](TESTING.md)

## DEV-008 · MySQL bootstrap wired into backend CI

Backend thorough CI now loads the checked-in core schema into its MySQL service before tests. Workflow shell checks and native isolated MySQL verification passed. Next, confirm which pending backend and dashboard changes to publish and verify the paired hosted CI runs. [Testing](TESTING.md)

## DEV-008 · Staging readiness assessed

Local cash-first and clean-install evidence is ready. The backend thorough CI job starts with an empty MySQL schema and omits the core bootstrap. The staging smoke covers login and order placement by default. Paired hosted checks, an authorized staging deployment with isolated test data, upgrade validation, and rollback evidence remain open. Next, integrate the verified MySQL bootstrap into backend thorough CI and verify the workflow locally before a hosted run. [Testing](TESTING.md)

## DEV-008 · Live browser cash checkout and invoice download passed

Verified cashier cash checkout and owner invoice download in Chrome against migrated isolated MySQL. Fixed missing price enrichment in the store-scoped product list while retaining its store access check. Next, assess staging verification readiness and remaining release checks. [Testing](TESTING.md)

## DEV-008 · Cash-first live API verification passed

Verified cash placement, receipt, completion, inventory reconciliation, cancellation rules, invoice reuse, PDF response, and cross-business denial on migrated isolated MySQL. All 16 targeted dashboard tests passed. Next, verify the cash-first POS and invoice download in the browser against the migrated backend. [Testing](TESTING.md)

## DEV-008 · Clean MySQL installation verified

The supported MySQL bootstrap is checked in at `ClappN/db/bootstrap/mysql8-core-schema.sql`. On an empty isolated schema Flyway reached V23, Hibernate validation passed, and test workspaces seeded. Running the bootstrap again correctly rejected the existing database and preserved Flyway history. Next, exercise the cash-first workflows on the migrated schema. [Testing](TESTING.md)

## DEV-008 · Permission level aligned and schema validation passed

V23 converts the legacy integer permission level to nullable text. Flyway migrated the schema-only legacy bootstrap through V23, Hibernate validation passed, and test workspaces seeded successfully. Next, define and verify a clean-install baseline that works without importing the historical dump. [Testing](TESTING.md)

## DEV-008 · Customer total-spent mapping aligned

Customer persistence uses BigDecimal for MySQL DECIMAL(12,2), while the existing domain and API numeric types stay compatible. All 13 customer service tests passed. The next schema validation blocker is the INTEGER-to-VARCHAR mismatch in `permission.level`. [Testing](TESTING.md)

## DEV-008 · MySQL baseline bootstrap investigated

Flyway applied V2–V22 after a schema-only legacy bootstrap. The development profile started and seeded test workspaces after synthetic sequence initialization. Production-style validation failed on the `customers.total_spent` decimal mapping. Next, align the entity mapping with the existing DECIMAL column and rerun schema validation to reveal any further drift. [Testing](TESTING.md)

## Dashboard overview live verification passed

Verified the overview in Chrome against local Spring Boot and isolated MySQL with seeded business owner and cashier accounts. Owner counts updated on store and business changes. Both accounts displayed only their permitted overview links. Fresh-schema Flyway bootstrap failed at V3, so Hibernate initialized a separate schema for runtime verification. [Testing](TESTING.md)

## Dashboard overview live verification pending

The configured local backend was not listening on port 9090 and the production frontend configuration points to an example host. Seven focused overview, shell, and workspace-scope tests passed locally. Live verification requires a reachable test deployment and signed-in accounts with representative roles and switchable businesses and stores. [Testing](TESTING.md)

## Responsive dashboard overview

Implemented the approved overview on the existing home route. It reuses the dashboard shell and shared cards, keeps the existing data sources, and applies the destination route rules to shortcut visibility. Metric loading resets on account or workspace changes. [Testing](TESTING.md)

## Responsive dashboard shell

Implemented the approved Craftline shell in `clapp-dashboard/src/components/shell`. Desktop and mobile share the same permission-filtered navigation. The workspace switcher remains available in the header at both sizes. The route table and route guards retain their existing behavior. [Testing](TESTING.md)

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
All eight settings verified on isolated V56 including resets, direct dashboard routes and representative transaction APIs. See TESTING.md. Cleanup complete.
Four-role capability access checks passed in Chrome and isolated API. Staff represented by cashier. Cleanup verified.
Live capability switches verified. Unsaved New Booking editor state lost after disable and re-enable. POS cart restored.
Booking draft test environment cleanup completed after database connection recovered. No test copy or dump remains.
