# Pending tasks and next implementations

Recorded 2026-12-29. Salon staff availability, professional selection, professional pricing, service add-ons, package staffing, rebooking, membership history and visit feedback are done. Current completed, partial, pending and deferred status lives in [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md). Capability canvases are stale relative to later delivery, online booking, shared-module, serial, reminder and salon staff work.

## Immediate

- Local `clapp` is at V71. Backend `0d6f2e4` returns MRP on customer catalog offers, stores the offering selling price at create, sells from that price after any priced lot, allows no-lot product sales, and keeps product and service catalogs off the business and store menu. Dashboard `8ae3c10` scrolls page content under fixed headers, pages list screens with a stable pager, shows names, highlights, filters and links instead of raw IDs, applies one compact type, tile and brand style, uses one content width on signed-in dashboard pages, keeps POS checkout on that same width and tile style, finishes the remaining shared headers, business type names and session password strip, gives the signed-in customer shop `/customer/home`, `/customer/products`, `/customer/services` and the other shop URLs, keeps selected delivery and order tab labels readable, uses smaller customer catalog tiles with readable **Add to cart** and **Order for pickup** labels, adds catalog tile shadows plus a grid or list switch that starts in grid on large screens and list on smaller screens, shows brand highlights as small clickable colored text, shows customer discounts while hiding category and master-product labels on the product display, keeps the catalog filters aligned under the header while the shop scrolls, shows two catalog list cards per row on screens 1120px and wider, and keeps dark theme names, prices, statuses and actions readable. Backend 9090 was restarted on the current source. Map or geocoded service coverage remains the next product follow-up.
- Map or geocoded locations for service coverage, and checking home visit addresses against coverage, are the next product follow-up.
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

- Kirana and supermarket: loose goods, fractional quantity, units, khata or credit, barcode, scale, UPI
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

Add map or geocoded locations for service coverage, and check home visit addresses against coverage.
