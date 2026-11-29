# Stripe setup

Premium is for faster bulk downloads, higher quality, and more links per batch. It is $28 a month or $120 a year. The monthly plan includes 500 links each calendar month (UTC). The yearly plan includes 350. After the limit you can download further, but with 100% ads. Stripe processes the card. FastSpring stays in the code for later: set `PAYMENT_PROVIDER=fastspring` only after that application is approved. The default is `stripe`.

The live product and prices already exist:

| | |
|---|---|
| Product | `prod_Via2mY7R49zUvf` (Bulk Media Downloader Premium) |
| Monthly | `price_1UhA2dD4yx4F1IOBP3bGgaXs`, lookup key `bmd_premium_monthly`, $28, tax inclusive. The previous $8 price is archived |
| Yearly | `price_1UhA2eD4yx4F1IOBIK4UO1hX`, lookup key `bmd_premium_yearly`, $120, tax inclusive. The previous $53 and $28 prices are archived |

Do not put the secret key in git, in `site/config.js`, or in this file.

## Railway variables

On the Railway service that serves `https://bulk-media-downloader-production.up.railway.app`:

```
PAYMENT_PROVIDER=stripe
STRIPE_SECRET_KEY=sk_live_...
STRIPE_WEBHOOK_SECRET=whsec_...
LICENSE_DB_PATH=/data/licenses.sqlite
```

Leave `STRIPE_PRICE_MONTHLY` and `STRIPE_PRICE_YEARLY` unset unless you replace the prices. The server looks up `bmd_premium_monthly` and `bmd_premium_yearly` first, and uses the price IDs above if the lookup fails. The plan stored on the account comes from that Stripe price, or from the price interval when the id is not one of these two.

`PREMIUM_LINK_LIMIT_MONTHLY` defaults to 500 and `PREMIUM_LINK_LIMIT_YEARLY` defaults to 350. Set either one to change that plan's cap. If a new variable is unset, `PREMIUM_MONTHLY_LINK_LIMIT` still applies to that plan.

Mount a Railway volume at `/data` before the first real payment. Without it, a new deploy can delete the SQLite file, including subscriptions and sign-in sessions.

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

Open the endpoint and reveal the signing secret. Copy it into `STRIPE_WEBHOOK_SECRET`. Stripe signs the raw body in the `Stripe-Signature` header. A bad signature is rejected. If the secret is unset, the endpoint answers 503 and records no subscription.

## Customer portal

In Stripe, Settings, Billing, Customer portal, turn the portal on and allow customers to cancel. The site calls `POST /api/portal` for the signed-in account and sends the browser to the portal URL Stripe returns. The return page is `https://bulkmediadownloader.com/pricing/`.

## What the customer does

1. On the pricing page they choose monthly or yearly. The button stays **Coming soon** until `STRIPE_SECRET_KEY` is set.
2. Stripe Checkout collects the email, tax, and the card. Promotion codes are allowed.
3. Stripe sends them to `https://bulkmediadownloader.com/thanks/?session_id=...`.
4. That page signs this browser in. The server ties Premium to the email when `checkout.session.completed` or `invoice.paid` arrives. No code is shown.
5. On another device, Sign in emails a one-time link to that address.
6. Account shows the plan, the renewal date, and links used and remaining this month (for example 480 used, 20 remaining on the monthly plan). After the limit you can download further, but with 100% ads, until the UTC month resets. Manage subscription opens the Stripe customer portal.
7. Cancel, an unpaid subscription, or a refund removes Premium from that email.

## Sign-in email

Magic links are sent from `EMAIL_FROM` (default `no-reply@bulkmediadownloader.com`).

Set one sender:

```
CLOUDFLARE_ACCOUNT_ID=
CLOUDFLARE_EMAIL_API_TOKEN=
EMAIL_FROM=no-reply@bulkmediadownloader.com
```

or, instead of the Cloudflare token:

```
RESEND_API_KEY=
EMAIL_FROM=no-reply@bulkmediadownloader.com
```

If neither is set on Railway, sign-in returns an error and no email is sent. Locally, with Railway variables unset, the link is printed in the server log.

The session cookie is `HttpOnly`, `Secure` when the request is HTTPS, and `SameSite=Lax`, for 180 days. For that cookie to be sent from `https://bulkmediadownloader.com` to the API, the API must be on the same site, for example `https://api.bulkmediadownloader.com`. A cookie set by `*.up.railway.app` is not sent on requests from the website.

## DNS to add, not applied here

Email Routing for `support@` is already in place. Do not delete its MX or routing records.

In Cloudflare, open **Compute & AI > Email Service > Email Sending**, choose **Onboard Domain** for `bulkmediadownloader.com`, and use **Add records and onboard**. Cloudflare shows the exact rows and can add them. Expect:

- a TXT record for SPF that authorizes Cloudflare's sending servers
- a CNAME or TXT record for DKIM

If an SPF TXT record already exists, the onboard step should merge it, not replace the Email Routing record with a second SPF TXT.

Optional DMARC, if you do not already have one:

- Name: `_dmarc`
- Type: TXT
- Value: `v=DMARC1; p=quarantine; rua=mailto:support@bulkmediadownloader.com`

For the sign-in cookie, add the API hostname on Railway and a DNS record:

- Type: CNAME
- Name: `api`
- Target: the Railway service hostname

Do not proxy that CNAME through Cloudflare's orange cloud until Railway's certificate is issued, or use Railway's documented Cloudflare settings. The website then calls `https://api.bulkmediadownloader.com`.

## Switch to FastSpring later

Set `PAYMENT_PROVIDER=fastspring` and the FastSpring variables in `docs/fastspring-setup.md`. Stripe webhooks can stay in place. New checkouts then use FastSpring. Existing Stripe subscriptions still renew through Stripe until they are canceled.
