# Pending tasks and next implementations

Recorded 2026-12-28 after professional selection on catalog booking. Salon staff availability and professional selection are done. The next code slice is professional-specific service pricing. Current completed, partial, pending and deferred status lives in [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md). Capability canvases are stale relative to later delivery, online booking, shared-module, serial, reminder and salon staff work.

## Immediate

- Backend 9090 and Vite 5173 were left running after the professional selection work.
- Refresh the capability canvases. They still mark shifts, leave and eligibility as missing, and still describe shared modules as incomplete.
- After every completed feature, update [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md) status, evidence and summary counts. Backend `b610895` and dashboard `90cb74b` are committed locally. Commit completed changes locally and push only when asked.

## Next salon implementations

Remaining salon slices:

1. **Professional-specific service pricing.** Price still comes from the store or catalog amount, not the assigned professional.
2. **Service add-ons.** Multi-service booking and packages exist. There is no add-on catalog.
3. **Rebooking** from a past visit. A customer can book again from the catalog or Request Booking.
4. **Membership history** as a customer timeline. Sold subscriptions, seats, renewals and visit quota already exist.
5. **Visit feedback.** Customers can rate a seller and services from completed orders. There is no feedback tied to one visit.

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

Implement professional-specific service pricing: let a store set a price for an employee on a service, fall back to the store service price, show it when a customer chooses a professional, and use it when the booking is billed.
