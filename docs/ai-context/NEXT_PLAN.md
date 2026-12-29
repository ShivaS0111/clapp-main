# Pending tasks and next implementations

Recorded 2026-12-28 after professional selection on catalog booking. Salon staff availability and professional selection are done. Professional pricing is verified. Service add-ons verified on an isolated V67 restore with backend 55b45e8 and dashboard 2d1b2f2.  Package staffing verified on an isolated V68 restore at backend a82628b and dashboard c91c446.  Customer rebooking verified in Chrome on an isolated V68 restore at backend 4160ff5 and dashboard 6064e03. Current completed, partial, pending and deferred status lives in [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md). Capability canvases are stale relative to later delivery, online booking, shared-module, serial, reminder and salon staff work.

## Immediate

- 2026-12-29 · Main local Clapp upgraded to V69 at backend 6a6896c and dashboard 1155ee8. Backend 9090 and dashboard 5173 running.
- 2026-12-29 · Package rebooking and disabled employee fixes verified on an isolated V69 copy at backend d3e3037 and dashboard 2c4e85b. Main backend 9090 restarted and dashboard 5173 responding. No migration required.
- Refresh the capability canvases. They still mark shifts, leave and eligibility as missing, and still describe shared modules as incomplete.
- After every completed feature, update [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md) status, evidence and summary counts. Backend `b610895` and dashboard `90cb74b` are committed locally. Commit completed changes locally and push only when asked.

## Next salon implementations

Verified salon features

2026-12-29 · Customer membership history verified on isolated V68 with backend 96ffea1 and dashboard bcd1f82.

2026-12-29 · Customer visit feedback verified on isolated V69 with backend 6a6896c and dashboard 1155ee8.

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

Confirm whether paid add-ons share the parent appointment or extend it before changing their duration policy.
