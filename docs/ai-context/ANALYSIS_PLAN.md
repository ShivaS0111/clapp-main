# Prioritized analysis plan

Tasks without an explicit status are pending approval, owner unassigned, verification pending. Work one slice at a time and checkpoint at each acceptance boundary. Start with [project map](PROJECT_MAP.md), [manifest](CONTEXT_MANIFEST.json) and [testing](TESTING.md).

## ASSESS-401 · P0 · Backend authorization and tenant scope

- Status: assessment complete. Owner: Codex. Verification: 38 targeted unit tests passed. End-to-end tenant behavior and owner policy confirmation remain open.

- Objective and scope: trace identity, permissions, business/store scope, and exception paths through usermanagement, shared security config and businessstore.
- Dependencies: owner approval and fresh Git evidence. Use [domain and decisions](DOMAIN_AND_DECISIONS.md).
- Acceptance: cite entry points, guards, tenant predicates and representative tests. Record source gaps and runtime verification status in `BACKEND_ASSESSMENT.md`.
- Result and follow-up: [backend assessment](BACKEND_ASSESSMENT.md). Confirm tenant-specific permission attribution and scope pairing before closing the end-to-end verification gap.

## ASSESS-402 · P1 · Remaining backend modules

- Status: assessment complete at source-review depth. Owner: Codex. All discovered feature packages have representative evidence across ASSESS-401 and ASSESS-402. Database/provider verification, documented policy questions and test discrepancies remain open. [Testing](TESTING.md)

- Objective and scope: assess orders/POS, inventory/catalog, promotions, payment/invoicing and membership first, then remaining feature packages by workflow. Use existing OpenAPI or Postman artifacts as an inventory aid.
- Dependencies: ASSESS-401 for security context. Blocker for runtime verification: confirmed test environment.
- Acceptance: per module document contracts, validation, auth and scope, persistence and transactions, states, integrations, tests and quantified evidence only where a denominator exists. Extend `BACKEND_ASSESSMENT.md`.
- Next action: begin ASSESS-501 after owner approval. Carry the backend findings forward when tracing active routes and clients.

## ASSESS-501 · P1 · Frontend routes and workflow clients

- Status: assessment complete at source-review depth. Owner: Codex. Active route families and frontend contract gaps are documented. Build and configured tests passed at the reviewed revision. Project-wide TypeScript checking and browser/live API verification remain open.

- Objective and scope: inventory active route/guard and auth paths, then inspect forms, services, state and user feedback by workflow. Include accessibility, responsive behavior, mock data and tests.
- Dependencies: ASSESS-401 for access comparison. Use [project map](PROJECT_MAP.md).
- Acceptance: create `FRONTEND_ASSESSMENT.md` with route, component and client evidence plus known runtime gaps.
- Next action: begin ASSESS-601 after approval and map one scoped order workflow from UI through the backend.

## ASSESS-601 · P1 · End-to-end capability map

- Status: assessment complete at source-review depth. Owner: Codex. Twenty-one capabilities have stable IDs and source-level coverage. Acceptance checks are proposed pending policy confirmation. End-to-end execution remains unverified.

- Objective and scope: map role-scoped onboarding and order/POS → payment → invoice first, then other evidenced workflows. Use stable feature IDs and the [assessment template](TEMPLATES.md).
- Dependencies: corresponding ASSESS-402 and ASSESS-501 slices, approved intent for acceptance criteria.
- Acceptance: produce `FEATURE_COVERAGE.md`, `API_UI_MAPPING.md`, `GAP_ANALYSIS.md` and `TECHNICAL_DEBT.md`. Distinguish verified, unverified, partial, missing, blocked, backend incomplete, internal, inapplicable and unknown states.
- Next action: begin ASSESS-701 after approval, consolidate readiness evidence and prioritize the roadmap without assuming an MVP denominator.

## ASSESS-701 · P2 · Verified readiness and development roadmap

- Status: assessment and roadmap complete at available evidence depth. Owner: Codex. Local checks and source evidence are reconciled. MVP requirements, staging and end-to-end verification remain open.

- Objective and scope: compare the owner's estimate with verified findings and prioritize gaps by MVP value, risk, dependency and complexity.
- Dependencies: ASSESS-601 and authoritative MVP criteria. Report unresolved requirements and unavailable verification environments.
- Acceptance: update [project status](PROJECT_STATUS.md), document any denominator and leave unknowns explicit, and produce a stable-ID development roadmap with acceptance, ownership, verification, blockers and next actions.
- Result and next action: [readiness assessment](PROJECT_STATUS.md) and [development roadmap](DEVELOPMENT_ROADMAP.md). Seek owner approval for DEV-001 and the isolated credential-log removal under DEV-002.
