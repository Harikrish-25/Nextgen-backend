from fastapi import APIRouter, HTTPException, Request
from datetime import datetime
from app.schemas.training import TrainingBookingRequest
from app.services.whatsapp_service import whatsapp_service
from app.utils.logger import logger
from app.utils.rate_limiter import limiter

router = APIRouter(prefix="/api/training", tags=["Training & Consulting"])

@router.post("/submit")
# @limiter.limit("3/minute")  # Temporarily disabled for testing
async def submit_training_request(request: Request, training: TrainingBookingRequest):
    """Submit training request and send WhatsApp notification"""
    try:
        logger.info(f"Training request received from {training.email}")
        
        # Convert training to dict and add timestamp
        training_data = training.dict()
        training_data["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        training_data["preferred_dates"] = [str(date) for date in training_data["preferred_dates"]]
        
        # Send WhatsApp notification
        success = await whatsapp_service.send_training_notification(training_data)
        
        # Always return success - WhatsApp is for notification only
        logger.info(f"Training request processed for {training.email} - WhatsApp status: {success}")
        return {
            "success": True,
            "message": "Training request submitted successfully! Our consultants will reach out within 24 hours.",
            "request_id": f"TRN_{int(datetime.now().timestamp())}",
            "whatsapp_sent": success
        }
            
    except Exception as e:
        logger.error(f"Training request error: {e}")
        raise HTTPException(
            status_code=500,
            detail="An error occurred while processing your request."
        )