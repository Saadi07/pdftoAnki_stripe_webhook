import stripe
from config.configuration import STRIPE_API_KEY 
stripe.api_key = STRIPE_API_KEY


hook = stripe.WebhookEndpoint.create(
  url="http://20.127.184.66:8003/stripe_payment/customer_subscribed",
  enabled_events=[
    "checkout.session.async_payment_succeeded",
    # "checkout.session.async_payment_failed",
    "checkout.session.completed",
    # "checkout.session.expired",
  ],
)


# hook = stripe.WebhookEndpoint.create(
#   url="https://5a0b-2407-d000-d-67c0-417a-584e-cc-10af.ngrok.io/stripe_payment/customer_unsubscribed",
#   enabled_events=[
#     "customer.subscription.deleted",
#   ],
# )