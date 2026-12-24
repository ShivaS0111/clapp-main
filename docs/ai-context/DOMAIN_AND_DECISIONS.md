# Domain and decisions

## Store packages (requested 2026-12-24)

- A package is a collection of store products, services, or both. Each line has its own quantity.
- Suggested package price is the sum of current item selling prices times quantity. Product selling price and purchase cost follow the first available priced FEFO lot. Service minimum cost is the package analog of product purchase cost. Package purchase cost is quantity times product purchase cost plus quantity times service minimum cost.
- Catalog services store minimum cost, MRP and selling price. Selling price cannot be below minimum cost.
- Package totals are purchase cost, MRP, selling price and discount against the package price. Discount is MRP total minus package price, not below zero.
- Package price can be edited. If a component price changes and the package price still equals the previous suggested price, the package price follows the new suggested price. The business is asked to review or edit the price.
- Package creation searches products and services offered by the active store, matching store names and business catalog names. The catalog list stays closed until a search, then matching items can be multi-selected. Show as product, service and package checkboxes choose catalog display. A package may have an expiry date. POS sells an active, unexpired package at the current package price as order item type 4 and allocates product component quantities from lots. Place-order snapshots the package products, services and per-package quantities onto the order line. Invoice generation copies that snapshot. Later package edits do not rewrite historical orders or invoices. [Verification](TESTING.md#order-and-invoice-package-contents)

## Lot and offering stock counts (requested 2026-12-24)

- Offering and lot stock show total quantity, blocked quantity, sold quantity and remaining quantity. Remaining is total minus blocked minus sold. Inactive lots contribute no remaining stock.
- Store Offered Products reads those counts from store inventory. Manage Lots and Product Details read them from each lot and use the same lot columns for purchase cost, MRP, selling price and received sales. Manage Lots defaults to all products, groups lots under each product, and keeps those groups collapsed until the product is clicked. [Verification](TESTING.md#manage-lots-grouped-products)

## Lot purchase cost and sales received (requested 2026-12-24)

- Lot lists show purchase cost only after the operator opens the info icon. The dialog includes unit purchase cost, quantity and entire lot price.
- Add Lot keeps entire lot price equal to quantity times purchase cost. Entering entire lot price sets purchase cost to that amount divided by quantity. The saved lot field remains unit purchase cost.
- Each lot row shows the amount received so far from completed sales of that lot. The info dialog lists quantity-by-price lines such as `10x120`. A line with a discount shows the original selling price and the discount, for example `3x35 (-5 discount)`. The line amount is quantity times selling price minus that discount. Line discounts and the item’s share of a bill discount are both included. The sum of the line amounts is the received total. [Verification](TESTING.md#lot-sales-discount)

## Catalog and lot MRP (requested 2026-12-23)

- Catalog products, catalog services and product lots may store an optional MRP. Selling price stays independent. When both MRP and selling price are present, selling price cannot exceed MRP. MRP cannot be negative.
- Product and service surfaces show MRP and a discount percent derived from MRP versus the current selling price. Zero percent is hidden. Checkout and promotions continue to use the current selling price.
- When a product selling price comes from a FEFO lot, that lot’s MRP is used if present. Otherwise the catalog MRP is used. [Verification](TESTING.md#catalog-and-lot-mrp)
- Store service offering MRP is the catalog master MRP. Changing MRP from Store Offered Services updates that catalog service. Selling-price history is stored per store service or product lot. MRP changes are not versioned in price history. [Verification](TESTING.md#lot-service-price-and-history)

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

## Cash and gateway checkout (requested 2026-12-24)

- POS checkout keeps cash as the default tender and also offers Razorpay and Stripe. Cash still records an explicit receipt. Gateway orders stay pending until provider evidence is verified: Razorpay checkout signature plus a captured or authorized payment of the saved amount, or a Stripe Checkout session whose payment status is paid.
- The local confirm endpoint is not used by POS. Placeholder Razorpay or Stripe keys fail initiation and leave the order unpaid. Paid cash and paid gateway orders cannot be cancelled without a refund flow. Enabling gateway checkout does not by itself mark the platform as collecting consideration for TCS. [Verification](TESTING.md#cash-and-gateway-checkout)

## GST compliance flow (requested 2026-12-24)

- Platform GST configuration records the operator GSTIN, whether the platform collects consideration, and the TCS rate. Default local cash POS does not collect consideration, so TCS stays zero. TCS applies only when the platform collects consideration for taxable supplies by another registered seller. Unregistered sellers and exempt, nil or non-GST supplies are excluded. Composition goods sold intra-state still attract TCS. TCS is 1% of taxable value excluding GST, split as CGST/SGST or IGST, and is deducted from seller settlement rather than added to the customer payable. [CBIC e-commerce FAQ](https://cbic-gst.gov.in/hindi/sectoral-faq.html) · [ONDC tax guidance](https://resources.ondc.org/guidanceontax)
- Business GST configuration stores GSTIN, taxpayer type, state, enrolment number and PAN. A regular or composition seller needs a GSTIN. An unregistered seller needs an enrolment number. Regular sellers cannot charge GST until a GSTIN is configured. Composition and unregistered sellers issue a bill of supply, cannot collect GST, and cannot make inter-state supplies.
- Products store HSN and services store SAC, plus taxable, exempt, nil or non-GST classification. Checkout copies those values onto the order line. In-store place of supply is the store GST state, otherwise the business state. Intra-state supplies use CGST and SGST. Inter-state supplies use IGST. An unset taxpayer type keeps the existing POS GST treatment so current checkout remains usable until the seller is configured.
- Invoices snapshot seller name, GSTIN, address, state, place of supply, HSN/SAC, taxable value, TCS and seller settlement. [Testing](TESTING.md#gst-compliance-flow)

## POS GST valuation

- Authorized catalog editors configure the GST treatment (none, included, or extra) and the applicable IGST rate or CGST and SGST/UTGST rates for each business product or service. V27 stores these nullable defaults. Store offerings inherit the linked master defaults and POS preloads them when adding a new cart line. Existing catalog records without configuration begin with no GST. POS operators may edit each line for that sale, with any change remaining in the cart and order snapshot. Classification, place of supply, exemptions and statutory invoice eligibility depend on the business configuration and applicable rules.
- Apply accepted sale-time line discounts and proportionally allocate accepted bill discounts to line amounts after line discounts. The invoice snapshots these discounts. For included GST, the backend divides by 100 plus the combined rate and calculates each supplied component separately. Extra components use the discounted base and are added to payable. The same server calculation drives preview and checkout. [CBIC Rule 35](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf#page=34) · [CBIC sectoral FAQ](https://cbic-gst.gov.in/hindi/sectoral-faq.html)

## DEV-006 · Product selling price and FEFO · 2026-12-19

- Decision owner: project owner. Approved during the catalog/checkout identity verification.
- The first available first-expiry-first-out (FEFO) lot with a current selling price sets the price for the entire order line. Skip unpriced lots for price selection. If no available lot has a current selling price, use the business product catalog amount.
- Catalog, product detail and checkout use the same scoped offering/lot relationship. The current price is fixed on the order line even when the requested quantity spans several lots, and later orders recalculate using the next available lot.
- Stock allocation follows the same FEFO ordering. Equal expiry timestamps use lot ID as a stable tie-breaker, undated lots come last, and direct lot price records use the actual lot ID.
- Alternatives considered were per-allocation pricing with split totals and a single store-offering selling price. The approved rule fits the current POS single unit-price model. [Testing](TESTING.md)
