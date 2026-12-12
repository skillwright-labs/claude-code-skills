---
name: stripe-payments-integration
description: Integrate Stripe payments correctly and securely, covering choosing Checkout vs. Payment Element vs. Payment Links, one-time payments, subscriptions and the customer portal, webhooks with signature verification and idempotent fulfilment, test mode and test cards, the Stripe CLI, handling failed payments and SCA/3D Secure, refunds and disputes basics, taxes with Stripe Tax, connecting accounts with Connect, and going live safely. Use when someone is adding payments or subscriptions to an app, debugging Stripe webhooks, or planning billing logic.
---

# Stripe Payments Integration

## Safety

Work in **test mode** with test keys (`sk_test_…`) until launch; never commit secret keys or log full card data (Stripe's hosted fields keep card data off your servers, which keeps PCI scope minimal). Secret keys only on the server; publishable keys in the browser. Restricted keys with minimal permissions for internal tools.

## 1. Choose the integration

| Need | Use |
|---|---|
| Fastest, no code | Payment Links |
| Hosted payment page, subscriptions, many methods | **Checkout Sessions** (recommended default) |
| Fully embedded custom UI | Payment Element (with PaymentIntents/SetupIntents or Checkout Sessions in embedded mode) |
| Subscriptions self-service | Billing + Customer Portal |
| Marketplaces/platforms paying others | Connect |

## 2. Checkout flow (server)

```javascript
// POST /api/checkout  (Node, stripe npm package)
import Stripe from 'stripe';
const stripe = new Stripe(process.env.STRIPE_SECRET_KEY);

export async function createCheckout(req, res) {
  const user = await requireUser(req);                 // your auth
  const session = await stripe.checkout.sessions.create({
    mode: 'payment',                                   // or 'subscription'
    line_items: [{ price: process.env.PRICE_ID, quantity: 1 }],   // price IDs from the Dashboard, never prices from the client
    customer_email: user.email,
    client_reference_id: user.id,
    success_url: `${process.env.APP_URL}/success?session_id={CHECKOUT_SESSION_ID}`,
    cancel_url: `${process.env.APP_URL}/pricing`,
  });
  res.json({ url: session.url });
}
```
Never trust amounts or prices sent from the browser. The success page is not proof of payment: **fulfil from webhooks**.

## 3. Webhooks (the source of truth)

```javascript
// Raw body required for signature verification: Express `express.raw({ type: 'application/json' })`;
// Next.js App Router: `const body = await req.text()`. Never parse JSON before constructEvent.
export async function webhook(req, res) {
  let event;
  try {
    event = stripe.webhooks.constructEvent(req.body, req.headers['stripe-signature'], process.env.STRIPE_WEBHOOK_SECRET);
  } catch (err) {
    return res.status(400).send(`Webhook signature verification failed`);
  }
  if (await alreadyProcessed(event.id)) return res.sendStatus(200);   // idempotency: events can arrive more than once
  switch (event.type) {
    case 'checkout.session.completed': {
      const session = event.data.object;
      if (session.payment_status !== 'unpaid') await fulfilOrder(session);   // 'paid', or 'no_payment_required' for trials/100% coupons;   // async methods: wait for checkout.session.async_payment_succeeded
      break;
    }
    case 'invoice.paid': await extendSubscriptionAccess(event.data.object); break;
    case 'invoice.payment_failed': await notifyPaymentFailed(event.data.object); break;
    case 'customer.subscription.deleted': await revokeAccess(event.data.object); break;
  }
  await markProcessed(event.id);
  res.sendStatus(200);
}
```
Return 2xx quickly (queue slow work); events can arrive out of order and be retried for days; store Stripe IDs (customer, subscription) on your user records. Local testing: `stripe listen --forward-to localhost:3000/api/webhooks` (use the `whsec_…` secret it prints as `STRIPE_WEBHOOK_SECRET` locally) and `stripe trigger checkout.session.completed`.

## 4. Subscriptions

Model products and prices in Stripe; base access on subscription status from webhooks (`active`, `trialing`, `past_due`, `canceled`, `unpaid`); use the Customer Portal for plan changes, payment method updates and cancellation; configure Smart Retries and dunning emails for failed payments; decide proration behaviour for upgrades/downgrades.

## 5. Payments edge cases

SCA/3D Secure is handled by Checkout and the Payment Element; test with Stripe's documented test cards (e.g. `4242 4242 4242 4242` success, and the authentication-required and decline cards in the docs). Refunds via the API or Dashboard (handle `charge.refunded`); respond to disputes with evidence promptly. Taxes: Stripe Tax or a tax provider; registration obligations depend on where customers are (verify with an accountant).

## 6. Going live checklist

Live keys in production env vars only, live webhook endpoint created with its own signing secret, all needed event types enabled, idempotent fulfilment tested, receipts/emails configured, statement descriptor set, refund policy and terms published, error monitoring on webhook failures, and a small real transaction tested and refunded.

## Output

Server and client code for the chosen integration, the webhook handler with signature verification and idempotency, the data model for storing Stripe IDs and access state, Stripe CLI test steps, and a go-live checklist.
