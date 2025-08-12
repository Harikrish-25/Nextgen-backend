from fastapi import APIRouter, HTTPException, Request
from datetime import datetime
from app.schemas.awareness import AwarenessBookingRequest
from app.services.whatsapp_service import whatsapp_service
from app.utils.logger import logger
from app.utils.rate_limiter import limiter

router = APIRouter(prefix="/api/awareness", tags=["Awareness Programs"])

@router.post("/submit")
# @limiter.limit("3/minute")  # Temporarily disabled for testing
async def submit_awareness_booking(request: Request, booking: AwarenessBookingRequest):
    """Submit awareness program booking and send WhatsApp notification"""
    try:
        logger.info(f"Awareness booking received from {booking.email}")
        
        # Convert booking to dict and add timestamp
        booking_data = booking.dict()
        booking_data["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        # preferred_date is already a string, no need to convert
        
        # Send WhatsApp notification
        success = await whatsapp_service.send_awareness_notification(booking_data)
        
        # Always return success - WhatsApp is for notification only
        logger.info(f"Awareness booking processed for {booking.email} - WhatsApp status: {success}")
        return {
            "success": True,
            "message": "Booking submitted successfully! Our team will contact you soon to confirm details.",
            "booking_id": f"AWR_{int(datetime.now().timestamp())}",
            "whatsapp_sent": success
        }
            
    except Exception as e:
        logger.error(f"Awareness booking error: {e}")
        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your booking."
        )

