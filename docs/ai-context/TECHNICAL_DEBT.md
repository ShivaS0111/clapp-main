# Technical debt

## Lifecycle status rules

- **DEBT-LIFECYCLE-01 · Duplicated status rules.** Backend `LifecycleStatuses` and `PaymentStatuses` and dashboard `src/common/lifecycleStatus.ts` each hold aliases and status sets. The backend open-order set also includes `RESCHEDULE_REQUESTED` and `RESCHEDULED`, and its settled set also includes `SERVICE_COMPLETED` and `BOOKING_CLOSED`. Update both sides together when a status rule changes.

## Migration documentation

- **DEBT-MIGRATION-01 · Migration README and checksum guard.** `ClappN/src/main/resources/db/migration/README.md` stops at V48 while migrations reach V57. `FlywayMigrationHistoryTest` pins checksums only for the earliest migrations. V54 and V55 add MySQL triggers, so database restores and test fixtures need to account for them.

## Scoped POS order

- **DEBT-601-01 · Contract drift.** Order detail has an unmatched payment lookup and a legacy invoice view shape. Align client models with the active contracts when the relevant workflow changes are approved. [API to UI mapping](API_UI_MAPPING.md)
- **DEBT-601-02 · Duplicate checkout abstractions.** The active POS page, its modal, the POS client, and standalone order, payment and invoice clients use parallel representations. Capture the active DTO boundaries and constrain future changes to the active path. [Frontend assessment](FRONTEND_ASSESSMENT.md)
- **DEBT-601-03 · Missing workflow verification.** Existing unit tests cover discount parsing, service logic and selected permission checks. Add database and browser acceptance evidence when runtime scope and test isolation are agreed. Cover rollback, settlement, lifecycle accounting and duplicate submissions. [Testing](TESTING.md)
- **DEBT-601-04 · Narrow test baseline.** The earlier project-wide frontend type-check failure was fixed. Recent passes mostly run focused backend suites and scoped ESLint. The latest recorded project-wide lint predates the customer app and lifecycle changes. [Testing](TESTING.md)

## Role permission audit

- **DEBT-ROLE-AUDIT · Audit retrieval and payload limits.** Durable `audit_event` rows now cover authentication, denials and mutating API calls. `/audit-events` lists those rows. The list API returns at most 200 rows and requires `user.read`. Request bodies are omitted, so the row records the action without the submitted fields. Permission denials can also write a companion HTTP denial row. [Testing](TESTING.md#dashboard-audit-view)

## Role-scoped onboarding

- **DEBT-601-05 · Inconsistent action authorization.** Business, store and employee pages mix read guards with separate backend write permissions. Map each visible action to its specific permission and scoped resource. [Onboarding mapping](API_UI_MAPPING.md#onb-001--create-a-business-and-provision-its-owner)
- **DEBT-601-06 · Disconnected provisioning and browser state.** Owner and employee provisioning use different entry points. Employee account creation precedes the assignment transaction, and browser workspace/cache state follows separate update paths. Verify retry, rollback and session isolation under the approved workflow. [Employee mapping](API_UI_MAPPING.md#onb-003--assign-an-employee-and-record-lifecycle) · [Workspace mapping](API_UI_MAPPING.md#onb-004--enter-the-assigned-workspace)

## Catalog-to-stock and promotions

- **DEBT-601-07 · Overlapping inventory mutation paths.** Lot create, lot replacement/deletion, manual transactions and aggregate-only stock adjustments have different persistence behavior. Maintain an explicit reconciliation model and add end-to-end integrity evidence when verification is approved. [Stock trace](API_UI_MAPPING.md#cat-003--price-and-stock-a-store-offering)
- **DEBT-601-08 · Promotion surfaces.** The store Promotions tab now reuses the live promotion management view. Unused mock store tab components remain in `src/components/store/tabs`. [Promotion trace](API_UI_MAPPING.md#cat-004--create-and-activate-a-promotion)

## Customer registration and bookings

- **DEBT-601-09 · Parallel address representations.** Inline address text and linked address records have separate persistence and scope checks. Record the authoritative representation per workflow and verify consistency where both are used. [Address trace](API_UI_MAPPING.md#cus-002--maintain-a-linked-address)
- **DEBT-601-10 · Divergent booking creation paths.** Standalone DTO and order-item nesting carry different linkage fields. Keep a single source of booking ownership and add contract evidence before changing either entry point. [Booking-to-order trace](API_UI_MAPPING.md#bkg-002--associate-a-booking-with-an-order)

## Account and permission administration

- **DEBT-601-11 · User model drift.** The dashboard uses string status, role and permission fields in a general mutation whose backend request represents enabled state and profile fields. Define distinct typed account-state, role assignment and permission contracts with observable outcomes. [User role trace](API_UI_MAPPING.md#iam-003--assign-user-roles-and-individual-permissions)
- **DEBT-601-12 · Inconsistent access refresh after privilege changes.** Shared role edits and individual save attempts can update local state before the server-resolved context reflects effective permissions. Verify refresh timing, invalidation and denied states across sessions. [Shared privileges trace](API_UI_MAPPING.md#iam-002--edit-shared-role-permissions)
