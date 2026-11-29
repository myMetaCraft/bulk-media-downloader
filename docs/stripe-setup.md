# Stripe setup

Premium is for faster bulk downloads, higher quality, and more links per batch. It is $8 a month or $28 a year. Stripe processes the card. FastSpring stays in the code for later: set `PAYMENT_PROVIDER=fastspring` only after that application is approved. The default is `stripe`.

The live product and prices already exist:

| | |
|---|---|
| Product | `prod_Via2mY7R49zUvf` (Bulk Media Downloader Premium) |
| Monthly | `price_1Uh8sXD4yx4F1IOBnxvOXzfa`, lookup key `bmd_premium_monthly`, $8, tax inclusive |
| Yearly | `price_1Uh8saD4yx4F1IOB8NNk98Q2`, lookup key `bmd_premium_yearly`, $28, tax inclusive |

Do not put the secret key in git, in `site/config.js`, or in this file.

## Railway variables

On the Railway service that serves `https://bulk-media-downloader-production.up.railway.app`:

```
PAYMENT_PROVIDER=stripe
STRIPE_SECRET_KEY=sk_live_...
STRIPE_WEBHOOK_SECRET=whsec_...
LICENSE_DB_PATH=/data/licenses.sqlite
```

Leave `STRIPE_PRICE_MONTHLY` and `STRIPE_PRICE_YEARLY` unset unless you replace the prices above. The server uses those two IDs by default.

Mount a Railway volume at `/data` before the first real payment. Without it, a new deploy can delete the SQLite file and every license key.

The secret key must be the live secret key. The prices above were created in live mode. A test key cannot charge them.

## Webhook

In the Stripe Dashboard, Developers, Webhooks, add an endpoint:

`https://bulk-media-downloader-production.up.railway.app/webhooks/stripe`

Send these events:

- `checkout.session.completed`
- `invoice.paid`
- `customer.subscription.updated`
- `customer.subscription.deleted`
- `charge.refunded`

Open the endpoint and reveal the signing secret. Copy it into `STRIPE_WEBHOOK_SECRET`. Stripe signs the raw body in the `Stripe-Signature` header. A bad signature is rejected. If the secret is unset, the endpoint answers 503 and issues no key.

## Customer portal

In Stripe, Settings, Billing, Customer portal, turn the portal on and allow customers to cancel. The site calls `POST /api/portal` with the license key and sends the browser to the portal URL Stripe returns. The return page is `https://bulkmediadownloader.com/pricing/`.

## What the customer does

1. On the pricing page they choose monthly or yearly. The button stays **Coming soon** until `STRIPE_SECRET_KEY` is set.
2. Stripe Checkout collects the email, tax, and the card. Promotion codes are allowed.
3. Stripe sends them to `https://bulkmediadownloader.com/thanks/?session_id=...`.
4. That page asks the server for the key. The server creates it when `checkout.session.completed` or `invoice.paid` arrives, tied to the email and the subscription id.
5. **Manage subscription** opens the Stripe customer portal for that key.
6. Cancel, an unpaid subscription, or a refund revokes the key.

## Switch to FastSpring later

Set `PAYMENT_PROVIDER=fastspring` and the FastSpring variables in `docs/fastspring-setup.md`. Stripe webhooks can stay in place. New checkouts then use FastSpring. Existing Stripe subscriptions still renew through Stripe until they are canceled.
