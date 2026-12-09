# CLAPP — Project Assessment Report (Current)

**Updated:** 29 Sep 2026  
**Scope:** Backend (`ClappN`) primary; frontend high level  
**Canonical detail:** [`ClappN/docs/BACKEND_STATUS.md`](ClappN/docs/BACKEND_STATUS.md) · **Prod ops:** [`ClappN/docs/PRODUCTION.md`](ClappN/docs/PRODUCTION.md)

---

## Executive summary

| Metric | Value |
|--------|-------|
| **Backend (existing modules, excl. keys/coupons/tax)** | **~98–99%** |
| **Production readiness (ops)** | **~75% → target 90%+ via env + smoke** |
| **Full platform (incl. marketing)** | **~72–78%** |
| **Frontend (rough)** | **~55–70%** |

Code for core POS/retail modules is essentially complete. Remaining production lift is **configuration and verification**, not feature rebuild.

---

## Where to put Stripe / Razorpay keys

Set **environment variables** (see `ClappN/.env.example`). Prod reads them via `application-prod.properties`.

| | Env |
|--|-----|
| Stripe | `STRIPE_SECRET`, `STRIPE_PUBLISHABLE`, `STRIPE_WEBHOOK_SECRET`, `PAYMENT_STRIPE_SUCCESS_URL`, `PAYMENT_STRIPE_CANCEL_URL` |
| Razorpay | `RAZORPAY_KEY_ID`, `RAZORPAY_KEY_SECRET`, `RAZORPAY_WEBHOOK_SECRET` |
| Enable subset | `APP_PAYMENT_PROVIDERS=stripe` and/or `razorpay` |

Webhook URLs: `/api/payments/webhook/stripe` and `/api/payments/webhook/razorpay`.  
Do **not** commit real keys into git.

---

## Production target checklist (to ~90%+ ops)

| # | Item | How |
|---|------|-----|
| 1 | Payment secrets set | Env vars above; confirm startup log `Payment secret checks passed` |
| 2 | Provider webhooks registered | Point to public API host webhook paths |
| 3 | SMTP | `APP_MAIL_MODE=smtp` + `SPRING_MAIL_*` |
| 4 | JWT + CORS + DB | `JWT_SECRET`, `APP_CORS_ORIGINS`, `SPRING_DATASOURCE_*` |
| 5 | Staging smoke | Login → order → pay → webhook → invoice PDF/email |
| 6 | Flyway | V1–V18 on classpath (`prod` profile) |

**Still optional / out of core POS bar:** coupons, deep tax, reports/approvals/vendor backends.

---

## Backend modules (live)

| Module | ~% |
|--------|-----|
| usermanagement | **92%** |
| membership | **95%** (`/api/memberships`) |
| employeemanagement | **92%** |
| businessstore | **95%** |
| businesstype | **92%** (+ optional default `amount`) |
| customermanagement | **92%** |
| addressmanagement | **90%** |
| inventorymanagement | **90%** |
| ordermanagement | **90%** |
| invoicemanagement | **88%** |
| paymentmanagement | **90%** code / ops = keys + smoke |
| couponmanagement | **5%** (excluded from 99% bar) |

**Pricing:** business `amount` optional default → store `store_item_price` override.

---

## Stack

Spring Boot **3.1.4** · Java **17** · MySQL + Flyway · JWT + UserScope · Stripe/Razorpay · Mail + OpenPDF · port **9090**

---

## Document history

| Date | Note |
|------|------|
| 1 Apr 2026 | Original (~62% / ~45% prod) — obsolete |
| 28 Sep 2026 | Security/payments corrected (~85–90% / ~65–70%) — superseded |
| 29 Sep 2026 | Catalog/membership/pricing + prod env guide; target ops 90%+ via secrets/SMTP/smoke |
