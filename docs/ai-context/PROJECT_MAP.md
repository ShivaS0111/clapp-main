# Project map

Discovery date: 2026-12-09. Paths below are relative to the workspace root.

## Repository boundaries

- Root `main` at `541ed2a9461dff0a5298dac186cb8661b9104cdf`. Its only tracked file at discovery was the locally modified `PROJECT_ASSESSMENT_REPORT.md`. Untracked entries included both application checkouts and `.cursor/`, `.idea/`, `.vscode/`.
- Backend `ClappN/`, branch `aug26-dev-2` at `263987db973787bae636356828edbd356feed3e2`. No staged paths at discovery. Local changes include promotions, membership history, order pricing, migrations V20/V21, tests and staging smoke. Logs and IDE/tool files are outside assessment scope.
- Frontend `clapp-dashboard/`, branch `2026-08-09-8tt0` at `8c105f85b2ec8903c2518d3956412c14d2de8787`. No staged paths at discovery. Local changes include auth/access, router migration, order/POS/payment/invoice clients and pages, and untracked promotions, deprecated routes, CI and Vitest configuration. Environment values were excluded.
- Both application folders have independent Git metadata. Run status and diffs in each checkout. Root Git sees the application directories as untracked containers.

## Backend

- [Maven build](../../ClappN/pom.xml) declares Java 17, Spring Boot 3.1.4, Spring Security, JWT, JPA, MySQL, Flyway, Springdoc, Actuator and Stripe dependencies. [ServerApplication](../../ClappN/src/main/java/biz/craftline/server/ServerApplication.java) is the Spring entry point.
- Under `ClappN/src/main/java/biz/craftline/server/`, shared packages include `config`, `enums`, `thorough` and `util`. The `feature` packages are addressmanagement, audit, businessstore, businesstype, couponmanagement, customermanagement, employeemanagement, gstcompliance, inventorymanagement, invoicemanagement, membership, ordermanagement, paymentmanagement, subscriptionmanagement and usermanagement.
- [Migrations](../../ClappN/src/main/resources/db/migration/README.md) run from V1 through V22 in the listing. V2 is named as a placeholder. Resource files include default/dev/prod/swagger configuration and Logback. GitHub Actions definitions include CI and staging smoke. Deployment execution and hosting topology remain unverified.
- Contract candidates include Springdoc configuration, [API reference](../../ClappN/docs/API_REFERENCE.md) and Postman collections. Verify them against active mappings and DTOs before relying on them. Existing [backend documentation index](../../ClappN/docs/DOCUMENTATION_INDEX.md) and [AI notes](../../ClappN/docs/AI_CONTEXT.md) are reference material.

## Frontend

- [Package configuration](../../clapp-dashboard/package.json) declares React 18, TypeScript, Vite, React Router 6, Tailwind, Axios, React Hook Form, Zod, ESLint and Vitest.
- `index.html` leads to [main.tsx](../../clapp-dashboard/src/main.tsx), [App.tsx](../../clapp-dashboard/src/App.tsx) and [MasterPage.tsx](../../clapp-dashboard/src/MasterPage.tsx). The current working tree declares active routes in MasterPage and contains route guards and permission configuration under `src/routes`. Older route files appear under `src/deprecated`.
- `src/features` contains auth and administration, business/store, employees, catalog and inventory, customers and bookings, subscriptions, promotions, POS and orders, payments and invoices, dashboards and reports. Shared code lives in `src/common` and `src/components`. Refer to [dashboard README](../../clapp-dashboard/README.md), Vite/TypeScript configuration, Vitest configuration and GitHub Actions CI for tooling.
