# Testing

- Backend evidence: Maven wrapper, Surefire and JaCoCo in `ClappN/pom.xml`, test sources under `ClappN/src/test`, GitHub Actions CI and staging smoke, and `ClappN/smoke/staging-smoke.ps1`. Examples include `PromotionEvaluatorTest`, `OrderCatalogPriceResolverTest` and `UserScopeResolverTest`.
- Frontend evidence: `clapp-dashboard/package.json` declares build, lint and Vitest scripts. The checkout contains `vitest.config.ts`, CI YAML, and tests including `discountMismatch.test.ts` and `BusinessPageNew.test.tsx`.
- Initialization verification covers repository inventory and context consistency. Application checks were not run.
- Before executing application checks, inspect profiles, services and data requirements. Routine candidates are `./mvnw.cmd test` from ClappN and `npm test`, `npm run build` and `npm run lint` from clapp-dashboard. Use a confirmed safe environment for migration, integration and staging smoke checks.
- For each check record command, directory, revision and relevant dirty scope, expected outcome, actual result and blockers. Record runtime and source-only evidence separately.
