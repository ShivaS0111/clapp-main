# Pending tasks and next implementations

Recorded 2026-12-28 after professional selection on catalog booking. Salon staff availability and professional selection are done. Professional pricing is verified. Service add-ons verified on an isolated V67 restore with backend 55b45e8 and dashboard 2d1b2f2. Main backend and database remain on V66. Assign different professionals per package service within one shared appointment window. Validate eligibility, availability and conflicts for every assigned professional. Current completed, partial, pending and deferred status lives in [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md). Capability canvases are stale relative to later delivery, online booking, shared-module, serial, reminder and salon staff work.

## Immediate

- Backend 9090 and Vite 5173 were left running after the professional selection work.
- Refresh the capability canvases. They still mark shifts, leave and eligibility as missing, and still describe shared modules as incomplete.
- After every completed feature, update [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md) status, evidence and summary counts. Backend `b610895` and dashboard `90cb74b` are committed locally. Commit completed changes locally and push only when asked.

## Next salon implementations

Remaining salon slices:

1. **Package staffing.** Assign different professionals per package service within one shared appointment window. Validate eligibility, availability and conflicts for every assigned professional.
2. **Rebooking** from a past visit. A customer can book again from the catalog or Request Booking.
3. **Membership history** as a customer timeline. Sold subscriptions, seats, renewals and visit quota already exist.
4. **Visit feedback.** Customers can rate a seller and services from completed orders. There is no feedback tied to one visit.

## Other product follow-ups

- Delivery fees, delivery areas and refunds for paid deliveries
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

Assign different professionals per package service within one shared appointment window. Validate eligibility, availability and conflicts for every assigned professional.
