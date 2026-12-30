# Business capabilities

## Rollout

Use a database backup and run the normal Flyway upgrade before serving the new backend. A V54 installation also picks up the separate V55 seller inbox migration. V56 adds an empty capability_setting table. No existing role, permission, store or business is rewritten. Deploy the updated dashboard with the updated server. Leave overrides empty until an administrator chooses to change behavior.

## Configuration

Store create also writes branch capability overrides. Offering products turns point of sale on. Offering services turns bookings on. Offering packages turns package sales on. Optional related switches can be left unset and configured later on this page. Capabilities for an offering the store does not sell are turned off for that store.

Open Organization → Business capabilities. System administrators can set defaults for a business type across tenants. A business owner or business administrator must have business.update and business-wide store access for the selected business. Select a branch in the workspace to edit that branch. System administrators can also manage the selected business or branch. Business type belongs to the store in the current schema.

Choose Enabled, Disabled or Inherit and save the row. Store overrides take priority over business overrides, then the store's type, then platform defaults. Inherit deletes one override. Business inheritance may vary by branch. Boolean switches default to enabled, except add-on duration extension and prescription upload, which stay off until a store chooses to use them. Maximum booking duration accepts 0 through 1440 minutes. Zero removes this additional cap. Existing scheduling constraints still apply. Home visits require bookings even if the home visit switch is enabled.

| Key | Server behavior |
| --- | --- |
| SERVICE_ADD_ONS | Enabled by default. Disabled stores hide extras and reject changes and new selections. Previously booked prices remain billable. |
| ADD_ON_EXTENDS_DURATION | Off by default. Customer bookings keep the parent duration and staff can lengthen the visit. When enabled, selected add-on durations extend slots, holds, staff availability, conflicts and the saved booking window. |
| PROFESSIONAL_PRICING | Disabling hides rate controls, blocks edits and uses regular prices for new bookings. Saved rates and booking price snapshots are retained. |
| POS | Staff order placement through POST /api/orders/new |
| BOOKINGS | Staff and customer booking validation, including ONLINE sessions, edits, slot search and rescheduling |
| HOME_VISITS | Home booking validation and customer catalog location choices. ONLINE bookings do not require this switch |
| PICKUP | Customer product offers and pickup checkout |
| DELIVERY | Customer home delivery offers and cash-on-delivery checkout |
| PACKAGES | Store package creation, updates, deletion and new POS package sales |
| SUBSCRIPTIONS | Plan changes, sales, renewals, seat changes and POS subscription lines |
| LOT_MANAGEMENT | Creating, editing or deleting lots. Existing stock allocation continues |
| PRESCRIPTION_UPLOAD | Off by default. When enabled, POS and customer checkout can attach an optional prescription ID and an optional image or PDF to the order. When disabled, checkout rejects those fields. |
| CREDIT | Enabled by default. POS can sell on credit to a saved customer, record the outstanding amount, and later accept a repayment. When disabled, checkout hides Credit and rejects credit orders. |
| MAX_BOOKING_MINUTES | Additional duration ceiling for booking validation and slot search |

Existing history, cancellation, status processing and unrelated invoicing remain available through their authorized APIs. Consider pending work and sold subscription obligations before disabling a destination. Mixed-store navigation keeps a link if any accessible active branch enables it. New transactions use the target store. Existing permission checks still apply.

## API and extension points

GET /api/me/context includes disabledPaths and manageCapabilities. GET /api/capabilities/types is system-only. GET /api/capabilities/{level}/{id} returns settings and inherited values. Select TYPE, BUSINESS or STORE. PUT /api/capabilities/{level}/{id}/{key} accepts {"mode":"SET","value":0} or {"mode":"INHERIT"}. Switches use 0 or 1. Each change records CAPABILITY_CHANGE with old and new values in audit_event. A change and its audit row commit together.

Register another supported setting in feature/capability/Capability.java, implement its rules through CapabilityEngine and enforce them at all relevant transaction entry points. Include matching navigation paths for seller destinations. Add tests for legacy defaults, unauthorized writes and target-store selection. New industry rules require implementation before administrators can enable them.
