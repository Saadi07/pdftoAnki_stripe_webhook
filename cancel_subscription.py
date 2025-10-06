import stripe
from config.configuration import STRIPE_API_KEY 
stripe.api_key = STRIPE_API_KEY

sub_id = "sub_1NjieqBq9wKpTouNqEgsDXH4"

res = stripe.Subscription.delete(
    sub_id,
)