from fastapi import APIRouter
from app.services.whatsapp_service import whatsapp_service
from app.utils.logger import logger

router = APIRouter(prefix="/api/test", tags=["Testing"])

@router.post("/whatsapp")
async def test_whatsapp():
    """Test WhatsApp message sending"""
    try:
        test_message = """🧪 *TEST MESSAGE*

This is a test message from NextGen SafeFood system.

If you receive this, WhatsApp integration is working correctly!

⏰ Test sent at: {timestamp}
        """.format(timestamp="2025-08-12 23:30:00")
        
        success = await whatsapp_service._send_message(test_message)
        
        return {
            "success": True,
            "message": "Test message processed. Check console logs for WhatsApp URL.",
            "whatsapp_attempted": success
        }
        
    except Exception as e:
        logger.error(f"WhatsApp test error: {e}")
        return {
            "success": False,
            "message": f"Test failed: {str(e)}"
        }
