from fastapi import APIRouter, HTTPException, Request
from datetime import datetime
from app.schemas.contact import ContactRequest
from app.services.whatsapp_service import whatsapp_service
from app.utils.logger import logger
from app.utils.rate_limiter import limiter

router = APIRouter(prefix="/api/contact", tags=["Contact"])

@router.post("/submit")
# @limiter.limit("5/minute")  # Temporarily disabled for testing
async def submit_contact_form(request: Request, contact: ContactRequest):
    """Submit contact form and send WhatsApp notification"""
    try:
        logger.info(f"Contact form received from {contact.email}")
        
        # Convert contact to dict and add timestamp
        contact_data = contact.dict()
        contact_data["timestamp"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Send WhatsApp notification
        success = await whatsapp_service.send_contact_notification(contact_data)
        
        # Always return success - WhatsApp is for notification only
        logger.info(f"Contact inquiry processed for {contact.email} - WhatsApp status: {success}")
        return {
            "success": True,
            "message": "Thank you for contacting us! We'll get back to you within 24 hours.",
            "inquiry_id": f"INQ_{int(datetime.now().timestamp())}",
            "whatsapp_sent": success
        }
            
    except Exception as e:
        logger.error(f"Contact form error: {e}")
        raise HTTPException(
            status_code=500,
            detail="An error occurred while sending your message."
        )