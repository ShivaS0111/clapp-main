# Prioritized analysis plan

All tasks below are **pending approval**, owner unassigned, verification pending. Shared blocker: this execution ends at phase 3. Work one slice at a time and checkpoint at each acceptance boundary. Start with [project map](PROJECT_MAP.md), [manifest](CONTEXT_MANIFEST.json) and [testing](TESTING.md).

## ASSESS-401 · P0 · Backend authorization and tenant scope

- Objective and scope: trace identity, permissions, business/store scope, and exception paths through usermanagement, shared security config and businessstore.
- Dependencies: owner approval and fresh Git evidence. Use [domain and decisions](DOMAIN_AND_DECISIONS.md).
- Acceptance: cite entry points, guards, tenant predicates and representative tests. Record source gaps and runtime verification status in `BACKEND_ASSESSMENT.md`.
- Next action: diff the ClappN baseline and trace one scoped business/store read from controller to query.

## ASSESS-402 · P1 · Remaining backend modules

- Objective and scope: assess orders/POS, inventory/catalog, promotions, payment/invoicing and membership first, then remaining feature packages by workflow. Use existing OpenAPI or Postman artifacts as an inventory aid.
- Dependencies: ASSESS-401 for security context. Blocker for runtime verification: confirmed test environment.
- Acceptance: per module document contracts, validation, auth and scope, persistence and transactions, states, integrations, tests and quantified evidence only where a denominator exists. Extend `BACKEND_ASSESSMENT.md`.
- Next action: begin with order pricing and the promotion evaluator in the current working tree.

## ASSESS-501 · P1 · Frontend routes and workflow clients

- Objective and scope: inventory active route/guard and auth paths, then inspect forms, services, state and user feedback by workflow. Include accessibility, responsive behavior, mock data and tests.
- Dependencies: ASSESS-401 for access comparison. Use [project map](PROJECT_MAP.md).
- Acceptance: create `FRONTEND_ASSESSMENT.md` with route, component and client evidence plus known runtime gaps.
- Next action: trace login and the first scoped route from MasterPage through the active HTTP client.

## ASSESS-601 · P1 · End-to-end capability map

- Objective and scope: map role-scoped onboarding and order/POS → payment → invoice first, then other evidenced workflows. Use stable feature IDs and the [assessment template](TEMPLATES.md).
- Dependencies: corresponding ASSESS-402 and ASSESS-501 slices, approved intent for acceptance criteria.
- Acceptance: produce `FEATURE_COVERAGE.md`, `API_UI_MAPPING.md`, `GAP_ANALYSIS.md` and `TECHNICAL_DEBT.md`. Distinguish verified, unverified, partial, missing, blocked, backend incomplete, internal, inapplicable and unknown states.
- Next action: map one order flow from UI action to request, authorization, persistence and user-visible result.

## ASSESS-701 · P2 · Verified readiness and development roadmap

- Objective and scope: compare the owner's estimate with verified findings and prioritize gaps by MVP value, risk, dependency and complexity.
- Dependencies: ASSESS-601 and authoritative MVP criteria. Report unresolved requirements and unavailable verification environments.
- Acceptance: update [project status](PROJECT_STATUS.md), document any denominator and leave unknowns explicit, and produce a stable-ID development roadmap with acceptance, ownership, verification, blockers and next actions.
- Next action: agree the assessed workflow denominator with the owner before calculating percentages.
