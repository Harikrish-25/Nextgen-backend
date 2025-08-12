from fastapi import APIRouter, HTTPException, Request
from datetime import datetime
from app.schemas.orders import OrderRequest
from app.services.whatsapp_service import whatsapp_service
from app.utils.logger import logger
from app.utils.rate_limiter import limiter

router = APIRouter(prefix="/api/orders", tags=["Orders"])

@router.post("/submit")
# @limiter.limit("5/minute")  # Temporarily disabled for testing
async def submit_order(request: Request, order: OrderRequest):
    """Submit order and send WhatsApp notification to admin"""
    try:
        logger.info(f"Order submission received from {order.customer_info.email}")
        
        # Convert order to dict and add timestamp
        order_data = order.dict()
        order_data["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Send WhatsApp notification
        success = await whatsapp_service.send_order_notification(order_data)
        
        # Always return success - WhatsApp is for notification only
        logger.info(f"Order processed for {order.customer_info.email} - WhatsApp status: {success}")
        return {
            "success": True,
            "message": "Order submitted successfully! You will receive confirmation shortly.",
            "order_id": f"ORD_{int(datetime.now().timestamp())}",
            "whatsapp_sent": success
        }
            
    except Exception as e:
        logger.error(f"Order submission error: {e}")
        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your order."
        )
