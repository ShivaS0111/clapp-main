# Domain and decisions

## Catalog and lot MRP (requested 2026-12-23)

- Catalog products, catalog services and product lots may store an optional MRP. Selling price stays independent. When both MRP and selling price are present, selling price cannot exceed MRP. MRP cannot be negative.
- Product and service surfaces show MRP and a discount percent derived from MRP versus the current selling price. Zero percent is hidden. Checkout and promotions continue to use the current selling price.
- When a product selling price comes from a FEFO lot, that lot’s MRP is used if present. Otherwise the catalog MRP is used. [Verification](TESTING.md#catalog-and-lot-mrp)

## Assigned-store catalog business types (requested 2026-12-23)

- Manage Products and Manage Services start with every business type used by the stores assigned to the signed-in user in the active business. Multiple assigned-store types are all selected.
- Add Product and Add Service use the same defaults. Edit keeps the saved record types. Clear all filters still shows the unfiltered catalog. [Verification](TESTING.md#assigned-store-business-type-defaults)

## Catalog multi assignment (requested 2026-12-23)

- A catalog product may belong to multiple business types, categories and brands. A catalog service may belong to multiple business types and categories. The first selected business type or brand remains the primary assignment for older readers.
- List filters match a row when it has any selected value in that dimension. Active dimensions combine together.
- Existing single-ID write fields remain accepted. [Verification](TESTING.md#catalog-multi-select)

## Manual sale-time discounts (owner approved 2026-12-20)

- Require order.discount in the store's owning business for explicit manual discount claims, plus order.create in that same business for placement or order.create/coupon.read for preview. BUSINESS_OWNER and SYSTEM_ADMIN receive the new permission through RBAC seed; other roles may receive an explicit grant. Coupon-only POS remains available to existing users.
- Evaluate eligible promotions first. Allocate promotion bill discount proportionally across post-promotion-line amounts; then apply each manual fixed or percentage line discount to the remaining line value. Apply fixed or percentage manual bill discount to the remaining cart and proportionally allocate it. Round monetary discounts and allocations to two decimal places at each stage. Calculate GST from each discounted line base using the existing included or extra treatment.
- Recompute manual inputs and tax using current server prices on both preview and placement. Reject unknown types, negative amounts, percentages exceeding 100% and fixed discounts exceeding the remaining price. Persist actual combined line and bill discounts and the manual type when applied. Manual amounts do not count as promotion redemptions. [Verification](TESTING.md)


The code and route names indicate a business/store administration and commerce domain with catalog, inventory, customers, bookings, promotions, orders, payments and invoices. These are discovery labels. Approved roles, scope rules, lifecycle transitions and workflow outcomes are pending evidence.

Current observed structure places the Spring service and dashboard in separate Git roots. This workspace-level knowledge base and six thin adapters are the initialization decision for `CTX-001`. Existing architecture and business rules require source or owner evidence before recording them as decisions.

For future decisions capture the task ID, date, decision owner, approval status, context, options considered, decision, consequences, and supporting paths. For business rules capture the authorizing requirement, relevant roles and scope, state transitions, enforcement locations and verification evidence.

## POS GST valuation

- Authorized catalog editors configure the GST treatment (none, included, or extra) and the applicable IGST rate or CGST and SGST/UTGST rates for each business product or service. V27 stores these nullable defaults. Store offerings inherit the linked master defaults and POS preloads them when adding a new cart line. Existing catalog records without configuration begin with no GST. POS operators may edit each line for that sale, with any change remaining in the cart and order snapshot. Classification, place of supply, exemptions and statutory invoice eligibility depend on the business configuration and applicable rules.
- Apply accepted sale-time line discounts and proportionally allocate accepted bill discounts to line amounts after line discounts. The invoice snapshots these discounts. For included GST, the backend divides by 100 plus the combined rate and calculates each supplied component separately. Extra components use the discounted base and are added to payable. The same server calculation drives preview and checkout. [CBIC Rule 35](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf#page=34) · [CBIC sectoral FAQ](https://cbic-gst.gov.in/hindi/sectoral-faq.html)

## DEV-006 · Product selling price and FEFO · 2026-12-19

- Decision owner: project owner. Approved during the catalog/checkout identity verification.
- The first available first-expiry-first-out (FEFO) lot with a current selling price sets the price for the entire order line. Skip unpriced lots for price selection. If no available lot has a current selling price, use the business product catalog amount.
- Catalog, product detail and checkout use the same scoped offering/lot relationship. The current price is fixed on the order line even when the requested quantity spans several lots, and later orders recalculate using the next available lot.
- Stock allocation follows the same FEFO ordering. Equal expiry timestamps use lot ID as a stable tie-breaker, undated lots come last, and direct lot price records use the actual lot ID.
- Alternatives considered were per-allocation pricing with split totals and a single store-offering selling price. The approved rule fits the current POS single unit-price model. [Testing](TESTING.md)
