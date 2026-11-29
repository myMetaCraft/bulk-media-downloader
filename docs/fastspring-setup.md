# FastSpring setup

Premium is two subscriptions. FastSpring is the seller of record when `PAYMENT_PROVIDER=fastspring`: they charge the card, add tax, and send the receipt. This server never sees the card number. When a subscription starts, Premium is tied to the buyer email. The thank-you page signs that browser in. No code is shown.

Nothing here is filled in yet. Leave every variable empty until FastSpring approves the store. The pricing buttons stay **Coming soon** until `site/config.js` has a store path and a product path.

Prices:

| Plan | Price | Suggested product path |
|---|---|---|
| Premium monthly | $28.00 USD every month | `premium-monthly` |
| Premium yearly | $120.00 USD every year | `premium-yearly` |

Twelve months at $28 would be $336. The yearly plan is $120, which is $10 a month and a 64% saving. Monthly includes 500 links each calendar month. Yearly includes 350. After the limit you can download further, but with 100% ads.

## What FastSpring asks for before they approve a seller

Have these ready. They review the site before live charges work.

- Legal name of the business, the address, and the person who owns the account.
- A government ID for that person, and tax details (EIN, VAT, or the local equivalent).
- A bank account for payouts.
- A public contact method on the site.
- The live pages, in English:
  - Terms: `https://bulkmediadownloader.com/terms/`
  - Privacy: `https://bulkmediadownloader.com/privacy/`
  - Refunds: `https://bulkmediadownloader.com/refund/`
  - Pricing, with both prices visible before checkout: `https://bulkmediadownloader.com/pricing/`
- A short description of the digital subscription: higher download limits on the website, not a download of copyrighted videos you do not own.

The free tool must keep working without an account. Do not hide the terms, privacy, or refund links.

## Create the two products

In the FastSpring app:

1. Open **Products** and create a subscription. Name it **Premium monthly**.
2. Set the path to `premium-monthly` (or another path you will copy exactly into the env and into `site/config.js`).
3. Price **$28.00 USD**. Billing interval **month**, length **1**. It renews until the customer cancels.
4. Create a second subscription, **Premium yearly**. Path `premium-yearly`. Price **$120.00 USD**. Interval **year**, length **1**.
5. Do not add a third checkout button. Both products unlock the same Premium limits.

## Storefront

1. Open the storefront that FastSpring gives you for the popup library (Store Builder). The path looks like `yourstore.onfastspring.com/popup-yourstore`.
2. For the hosted fallback, the product URLs are `https://yourstore.onfastspring.com/premium-monthly` and `https://yourstore.onfastspring.com/premium-yearly`.
3. Set the completion page, if the storefront asks for one, to `https://bulkmediadownloader.com/thanks/`. The popup also sends the order id to that page itself.

## Webhook

1. Open **Developer Tools**, then **Webhooks**.
2. URL: `https://bulk-media-downloader-production.up.railway.app/webhooks/fastspring`
3. Turn on these events:
   - `subscription.activated`
   - `subscription.charge.completed`
   - `subscription.canceled` (and `subscription.deactivated` if it is listed separately)
   - `order.completed`
   - `return.created` so a refund revokes the key
4. Set the **HMAC SHA256 Secret**. FastSpring signs the raw body and sends `X-FS-Signature`. Copy that secret once. It is shown when you create it. Put it only in Railway as `FASTSPRING_WEBHOOK_SECRET`.
5. If there is a switch for expanded payloads, turn it on so the email address is included. Without the email, the key is still issued and tied to the subscription id.

A request with a bad or missing signature is rejected. If the secret is unset, the endpoint answers 503 and issues no key.

## Railway

The live API stays on Railway. In the service variables, set:

```
FASTSPRING_STORE=yourstore.onfastspring.com/popup-yourstore
FASTSPRING_PRODUCT_MONTHLY=premium-monthly
FASTSPRING_PRODUCT_YEARLY=premium-yearly
FASTSPRING_WEBHOOK_SECRET=the secret from the webhook form
LICENSE_DB_PATH=/data/licenses.sqlite
```

Add a Railway volume mounted at `/data` before you rely on this. Without a volume, a new deploy can delete the SQLite file and every key with it.

If both product variables are empty, any FastSpring subscription event grants Premium. After you set them, a different product path does not.

## The website

In `site/config.js`:

```javascript
window.BMD_FASTSPRING = {
  store: "yourstore.onfastspring.com/popup-yourstore",
  monthly: "premium-monthly",
  yearly: "premium-yearly"
};
```

Those three values are public. Do not put `FASTSPRING_WEBHOOK_SECRET` in that file, in git, or in the page.

Commit and let GitHub Pages publish. Each pricing button opens the FastSpring popup for that product. If the popup library does not load, the button opens the hosted product URL instead. Until `store` and the matching product path are non-empty, the button stays **Coming soon**.

## What the customer does

1. They choose monthly or yearly.
2. FastSpring checks out and returns them to `/thanks/?order=...`.
3. That page signs the browser in. Premium is tied to the buyer email.
4. On another device, Sign in emails a one-time link.

Canceling or a refund removes Premium from that email.
