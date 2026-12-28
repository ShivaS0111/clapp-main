# Pending tasks and next implementations

Recorded 2026-12-28 after salon staff availability. Salon staff availability is done. The next code slice is professional selection on catalog booking. Current completed, partial, pending and deferred status lives in [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md). Capability canvases are stale relative to later delivery, online booking, shared-module, serial, reminder and salon staff work.

## Immediate

- Restart the backend on 9090 and Vite on 5173. Both were stopped and are currently down.
- Refresh the capability canvases. They still mark shifts, leave and eligibility as missing, and still describe shared modules as incomplete.
- After every completed feature, update [FEATURE_ANNEXURE.md](FEATURE_ANNEXURE.md) status, evidence and summary counts. Nested backend `92acd9b` and dashboard `2bbe633` working trees were clean at the last check. Do not commit unless asked.

## Next salon implementations

Documented successor after the staff-availability slice:

1. **Professional selection** on catalog appointment booking. Staff assignment and the subscription picker already exist. Catalog appointment booking has no employee picker.
2. **Professional-specific service pricing.** Price still comes from the store or catalog amount, not the assigned professional.
3. **Service add-ons.** Multi-service booking and packages exist. There is no add-on catalog.
4. **Rebooking** from a past visit. A customer can book again from the catalog or Request Booking.
5. **Membership history** as a customer timeline. Sold subscriptions, seats, renewals and visit quota already exist.
6. **Visit feedback.** Seller ratings exist. Visit-level feedback does not.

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
- GST signed-in verification
- Express Saloons: eight packages still pending terms; branch stock, prices, durations, hours and contact details
- Native seller push, deferred
- Cash-first release gate: paired CI, staging and isolated tenant verification

## Next exact action

Implement professional selection on catalog booking: reuse the existing employee list, store `customerMayChooseEmployee` setting, shift, leave and eligibility rules, and `staffId` on customer booking create.
