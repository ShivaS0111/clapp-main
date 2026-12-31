# Pending tasks and next implementations

Recorded 2026-12-30. Salon staff availability, professional selection, professional pricing, service add-ons, package staffing, rebooking, membership history and visit feedback are done. Current completed, partial, pending and deferred status lives in [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md). Capability canvases are stale relative to later delivery, online booking, shared-module, serial, reminder and salon staff work.

## Immediate

- Local `clapp` is PostgreSQL at Flyway V3. Start the portable server with workspace `start-postgres.ps1` when it is down. Backend `9660cc3` runs the app against that database and seeds configuration data only. Backend `78a4e4f` stores a customer credit balance and ledger for POS credit sales and later repayments. Dashboard `54f0688` keeps Cash as the default POS tender, sells on credit to a saved customer, records the outstanding amount, and accepts repayments on customer detail. Backend `1d55253` accepts public business signup and stores website 3 theme and content settings. Design 1 `fb065a2` serves the dark public site from `websites/1` on port 5174. Design 2 `e9ab167` serves the light public site from `websites/2` on port 5176. Website 3 `9cc7906` serves `websites/3` on port 5177 with regular or detailed content and Harbor, Linen, Ink and Grove themes. Dashboard `78a9974` lets Clapp admin publish those website 3 choices on `/public-site`. Official Facebook, Instagram and YouTube URLs still need to be added to the site settings. A printable customer credit statement is still absent. Backend `801a75d` sends account created, invite, password-reset, account status and staff-access emails, and requires a new password after an invite login. Dashboard `781be70` completes password recovery and the first-login reset. Dashboard `5e48af8` keeps the customer shop and dashboard body within the header width. Dashboard `04687e6` uses `#1b24219e` on dark theme tiles. Dashboard `d674b9e` makes `/user-role-permissions` and `/privileges` easier to read. Dashboard `5099c65` makes the dark gray background translucent. Dashboard `7586d53` shows the latest store orders first on `/store/:id`. Dashboard `b866140` makes dark dashboard tiles and cards translucent. Dashboard `7d70915` matches the header and Craftline bar height and color, and keeps a vertical line between the sidebar and the page. Dashboard `584d8d9` softens dark theme dividers. Dashboard `78cbcee` keeps the business list description behind an info icon. Backend `f67685f` stores optional catalog search names and matches every search word. Dashboard `91e79bd` uses that matcher on customer, staff, POS, package and subscription search, and the catalog forms save search names. Map or geocoded service coverage remains the next product follow-up. A pharmacist dispense grant, prescription-only products and a separate dispense status remain later pharmacy work. Customer order, booking and seller emails were not requested.
- Map or geocoded locations for service coverage, and checking home visit addresses against coverage, are the next product follow-up.
- Kavya Ladies Corner can sell and book on store Kavya. Express Saloons can book Haircut on both branches. Add selling prices, minimum cost and MRP for the remaining Express salon services before those services can be booked.
- Review the draft master catalogs in `docs/master-catalog/`. They cover all 129 business types and reuse the live boutique, salon and Hair Care Combo rows. Import is not done.
- Refresh the capability canvases. They still mark shifts, leave and eligibility as missing, and still describe shared modules as incomplete.
- After every completed feature, update [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md) status, evidence and summary counts. Commit completed changes locally and push only when asked.

## Next salon implementations

The original salon list is complete: professional pricing, service add-ons, rebooking, membership history, visit feedback and the store add-on duration choice.

## Other product follow-ups

- Map or geocoded locations for service coverage, and checking home visit addresses against coverage
- Web push for customer messages
- Standalone seller website for one business or store

## Later verticals

After salon, the original checklist still has open work in:

- Kirana and supermarket: loose goods, fractional quantity, units, printable customer statements, barcode, scale, UPI
- Boutique, tailoring and alterations
- Fashion and imitation jewellery
- Home cleaning and appliance servicing
- Gym, yoga and coaching
- Bakery, café and restaurant
- Gold, silver and diamond jewellery
- Travel agency and tour packages
- Car dealership
- Car and bike service
- Hotel and lodge
- Pharmacy and clinic, plus the remaining areas on the capability list

## Still open outside new features

- Paid pickup refund: the owner still lacks `order.refund`; needs a CSR or another granted account
- Live CSR walk-in completion
- Gateway capture with real sandbox keys
- Platform GST settings and a taxed GST sale
- Live signed-in checks for seller activity, two-way chat, coupon assignment, customer delivery through the delivery steps, service coverage discovery, professional selection, store staff navigation and the store tabs
- Express Saloons: eight packages still pending terms; branch stock, prices, durations, hours and contact details
- Native seller push, deferred
- Cash-first release gate: paired CI, staging and isolated tenant verification

## Next exact action

Add the first store, catalog, offerings and lots for Kavya Ladies Corner and Express Saloons.
