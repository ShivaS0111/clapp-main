# Project map

Discovery date: 2026-12-09. Inventory refreshed 2026-12-28. Paths below are relative to the workspace root.

## Repository boundaries

- Current checkpoint on 2026-12-28: root `main` at `92d66df`, backend `ClappN/` `dec26-dev` at `165774b`, frontend `clapp-dashboard/` `2026-08-09-8tt0` at `eaf3498`. Root tracks the shared context in `docs/ai-context` and assistant adapters (`AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, `.cursor/rules`, `.github/copilot-instructions.md`, `.windsurf/rules`).
- At discovery, root `main` was at `541ed2a9461dff0a5298dac186cb8661b9104cdf`. Its only tracked file at discovery was the locally modified `PROJECT_ASSESSMENT_REPORT.md`. Untracked entries included both application checkouts and `.cursor/`, `.idea/`, `.vscode/`.
- At discovery, backend `ClappN/` was on branch `aug26-dev-2` at `263987db973787bae636356828edbd356feed3e2`. No staged paths at discovery. Local changes include promotions, membership history, order pricing, migrations V20/V21, tests and staging smoke. Logs and IDE/tool files are outside assessment scope.
- At discovery, frontend `clapp-dashboard/` was on branch `2026-08-09-8tt0` at `8c105f85b2ec8903c2518d3956412c14d2de8787`. No staged paths at discovery. Local changes include auth/access, router migration, order/POS/payment/invoice clients and pages, and untracked promotions, deprecated routes, CI and Vitest configuration. Environment values were excluded.
- Both application folders have independent Git metadata. Run status and diffs in each checkout. Root Git sees the application directories as untracked containers.

## Backend

- [Maven build](../../ClappN/pom.xml) declares Java 17, Spring Boot 3.1.4, Spring Security, JWT, JPA, MySQL, Flyway, Springdoc, Actuator and Stripe dependencies. [ServerApplication](../../ClappN/src/main/java/biz/craftline/server/ServerApplication.java) is the Spring entry point.
- Under `ClappN/src/main/java/biz/craftline/server/`, shared packages include `config`, `enums`, `thorough` and `util`. The `feature` packages are addressmanagement, audit, businessstore, businesstype, capability, couponmanagement, customerapp, customermanagement, employeemanagement, expresssaloons, gstcompliance, inventorymanagement, invoicemanagement, membership, ordermanagement, paymentmanagement, sellerpush, subscriptionmanagement and usermanagement.
- [Migrations](../../ClappN/src/main/resources/db/migration/README.md) run from V1 through V57. The README describes migrations through V48. V49 adds service brands, V50 store country and order/invoice currency, V51 customer wishlists, V52 pickup cash refunds, V53 seller ratings, V54 seller web push, V55 the seller inbox, V56 capability settings and V57 the lifecycle and payment status remap. V2 is named as a placeholder. Resource files include default/dev/prod/swagger configuration and Logback. GitHub Actions definitions include CI and staging smoke. Deployment execution and hosting topology remain unverified.
- Contract candidates include Springdoc configuration, [API reference](../../ClappN/docs/API_REFERENCE.md) and Postman collections. Verify them against active mappings and DTOs before relying on them. Existing [backend documentation index](../../ClappN/docs/DOCUMENTATION_INDEX.md) and [AI notes](../../ClappN/docs/AI_CONTEXT.md) are reference material. [Seller web push](../../ClappN/docs/SELLER_WEB_PUSH.md) covers push configuration.
- Local development uses backend port 9090 and MySQL database `clapp` on 127.0.0.1:3306. Hibernate runs with `ddl-auto=validate`, so schema changes need a Flyway migration.

## Frontend

- [Package configuration](../../clapp-dashboard/package.json) declares React 18, TypeScript, Vite, React Router 6, Tailwind, Axios, React Hook Form, Zod, ESLint and Vitest.
- `index.html` leads to [main.tsx](../../clapp-dashboard/src/main.tsx), [App.tsx](../../clapp-dashboard/src/App.tsx) and [MasterPage.tsx](../../clapp-dashboard/src/MasterPage.tsx). `main.tsx` serves the public `/express-saloons` catalog directly. MasterPage renders `CustomerAppPage` for accounts whose roles are only CUSTOMER or GUEST, and otherwise declares the staff routes. Route guards and permission configuration live under `src/routes`. Older route files appear under `src/deprecated`.
- Staff routes include `/capabilities`, `/audit-events`, `/home-visits`, `/subscriptions`, `/packages`, `/gst-settings`, `/payment/callback`, `/pos`, `/orders` and `/orders/:orderId`, alongside the catalog, store, customer, booking, invoice and administration routes.
- `src/features` contains auth and administration, audit, capabilities, business/store, employees, catalog and inventory, customers and bookings, the customer app, Express Saloons, subscriptions, packages, promotions, GST, POS and orders, payments and invoices, dashboards and reports. Shared code lives in `src/common` and `src/components`. `src/common/lifecycleStatus.ts` normalizes order, booking and payment statuses. `public/seller-push.js` is the seller push service worker. Vite serves the dashboard on port 5173. Refer to [dashboard README](../../clapp-dashboard/README.md), Vite/TypeScript configuration, Vitest configuration and GitHub Actions CI for tooling.
