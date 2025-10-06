from fastapi import  APIRouter , Request , HTTPException 
from config.logger import logger
from service.payment_service import customer_subscribed_service , customer_unsubscribed_service

payment_router = APIRouter(
    prefix="/stripe_payment",
    tags=["stripe_payment"],
    responses={404: {"description": "Not found"}},
)

# webhook called by Stripe (upgrade / subscribed / downgrade)
@payment_router.post("/customer_subscribed")
async def payment(request:Request):
    try:
        event = await request.json()
        response  = customer_subscribed_service(event)
        return {"success":"ok"}
    except Exception as e:
        logger.error(f"Error at evaluating stripe customer_subscribed webhook request : {e}")
        return {"success":"ok"}


# webhook called by Stripe (unsubscribed)
@payment_router.post("/customer_unsubscribed")
async def payment(request:Request):
    try:
        event = await request.json()
        response = customer_unsubscribed_service(event)
        return {"success":"ok"}
    except Exception as e:
        logger.error(f"Error at evaluating stripe customer_unsubscribed webhook request : {e}")
        return {"success":"ok"}