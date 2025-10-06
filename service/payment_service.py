import stripe
from config.configuration import STRIPE_API_KEY , PAYMENT_PLANS
from database.db import db

stripe.api_key = STRIPE_API_KEY

def customer_subscribed_service(event):
    customer_id = event['data']['object']['customer']
    user_email = event['data']['object']['customer_email'] 
    payment_status = event['data']['object']['payment_status']
    event_type = event['type']
    if((event_type=="checkout.session.completed" and payment_status=="paid") or (event_type=="checkout.session.async_payment_succeeded" and payment_status=="paid")):
        plan_id = event['data']['object']['metadata']['plan_id']
        plan_name = PAYMENT_PLANS[plan_id]
        updated_record = db['users'].update_one({"email":user_email},{"$set": { "subscribed_plan":plan_name}})
        return True
    
    return False
    
def customer_unsubscribed_service(event):
    user_email = event['data']['object']['customer_email'] 
    event_type = event['type']

    if(event_type=="customer.subscription.deleted"):
        updated_record = db['users'].update_one({"email":user_email},{"$set": { "subscribed_plan":'free'}}) 
        return True
  
    return False