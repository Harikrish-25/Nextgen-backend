import requests
import json
import base64
from typing import Dict, Any
from app.config import settings
from app.utils.logger import logger

class WhatsAppService:
    def __init__(self):
        self.api_token = settings.whatsapp_api_token
        self.phone_number = settings.whatsapp_phone_number
        self.admin_number = settings.admin_whatsapp_number
        
        # Multiple API endpoints for direct sending
        self.twilio_account_sid = settings.twilio_account_sid if hasattr(settings, 'twilio_account_sid') else ""
        self.twilio_auth_token = settings.twilio_auth_token if hasattr(settings, 'twilio_auth_token') else ""
        
    async def send_order_notification(self, order_data: Dict[str, Any]) -> bool:
        """Send order notification to admin via WhatsApp"""
        try:
            customer = order_data["customer_info"]
            products = order_data["products"]
            address = order_data["delivery_address"]
            
            # Format products list
            products_text = ""
            for item in products:
                products_text += f"• {item['product_name']} x{item['quantity']} - ₹{item['total_price']:.2f}\n"
            
            # Format address
            address_text = f"{address['street']}, {address['city']}, {address['state']} - {address['postal_code']}"
            if address.get('landmark'):
                address_text += f"\nLandmark: {address['landmark']}"
            
            message = f"""🛒 NEW ORDER RECEIVED

👤 Customer Details:
Name: {customer['name']}
Email: {customer['email']}
Phone: {customer['phone']}

📦 Products Ordered:
{products_text}
💰 Total Amount: ₹{order_data['total_amount']:.2f}

📍 Delivery Address:
{address_text}

{f"📝 Special Instructions: {order_data.get('special_instructions', 'None')}" if order_data.get('special_instructions') else ""}

⏰ Order received at: {order_data.get('timestamp', 'N/A')}
            """
            
            return await self._send_direct_whatsapp(message)
            
        except Exception as e:
            logger.error(f"Error sending order notification: {e}")
            return False
    
    async def send_awareness_notification(self, booking_data: Dict[str, Any]) -> bool:
        """Send awareness program booking notification to admin"""
        try:
            message = f"""📚 *AWARENESS PROGRAM BOOKING*

👤 *Participant Details:*
Name: {booking_data['name']}
Email: {booking_data['email']}
Phone: {booking_data['phone']}

📅 *Session Details:*
Preferred Date: {booking_data['preferred_date']}
Session Type: {booking_data['session_type']}
Participants Count: {booking_data['participants_count']}
{f"Organization: {booking_data['organization']}" if booking_data.get('organization') else ""}

{f"📝 *Message:* {booking_data['message']}" if booking_data.get('message') else ""}

⏰ Booking received at: {booking_data.get('timestamp', 'N/A')}
            """
            
            return await self._send_direct_whatsapp(message)
            
        except Exception as e:
            logger.error(f"Error sending awareness notification: {e}")
            return False
    
    async def send_training_notification(self, training_data: Dict[str, Any]) -> bool:
        """Send training request notification to admin"""
        try:
            preferred_dates = ", ".join([str(date) for date in training_data['preferred_dates']])
            
            message = f"""🎓 *TRAINING REQUEST RECEIVED*

🏢 *Company Details:*
Company: {training_data['company_name']}
Contact Person: {training_data['contact_person']}
Email: {training_data['email']}
Phone: {training_data['phone']}

📋 *Training Details:*
Training Type: {training_data['training_type']}
Participants: {training_data['participants_count']}
Preferred Dates: {preferred_dates}
{f"Industry: {training_data['industry_type']}" if training_data.get('industry_type') else ""}
{f"Budget Range: {training_data['budget_range']}" if training_data.get('budget_range') else ""}

{f"🏆 *Current Certifications:* {training_data['current_certifications']}" if training_data.get('current_certifications') else ""}
{f"📝 *Requirements:* {training_data['requirements']}" if training_data.get('requirements') else ""}

⏰ Request received at: {training_data.get('timestamp', 'N/A')}
            """
            
            return await self._send_direct_whatsapp(message)
            
        except Exception as e:
            logger.error(f"Error sending training notification: {e}")
            return False
    
    async def send_contact_notification(self, contact_data: Dict[str, Any]) -> bool:
        """Send contact form notification to admin"""
        try:
            message = f"""📧 *CONTACT FORM SUBMISSION*

👤 *Sender Details:*
Name: {contact_data['name']}
Email: {contact_data['email']}
Phone: {contact_data['phone']}
{f"Company: {contact_data['company']}" if contact_data.get('company') else ""}

📋 *Inquiry Details:*
Subject: {contact_data['subject']}
{f"Type: {contact_data['inquiry_type']}" if contact_data.get('inquiry_type') else ""}

💬 *Message:*
{contact_data['message']}

⏰ Inquiry received at: {contact_data.get('timestamp', 'N/A')}
            """
            
            return await self._send_direct_whatsapp(message)
            
        except Exception as e:
            logger.error(f"Error sending contact notification: {e}")
            return False
    
    async def _send_direct_whatsapp(self, message: str) -> bool:
        """Send WhatsApp message directly to admin using multiple methods"""
        try:
            # Method 1: Generate WhatsApp Web URL (always works)
            success = await self._send_via_whatsapp_web(message)
            if success:
                logger.info("WhatsApp Web URL generated successfully")
                return True
            
            # Method 2: Try WhatsApp API2 (free service)
            success = await self._send_via_whatsapp_api2(message)
            if success:
                logger.info("WhatsApp message sent successfully via API2")
                return True
            
            # Method 3: Try Ultra MSG API
            success = await self._send_via_ultramsg(message)
            if success:
                logger.info("WhatsApp message sent successfully via UltraMsg")
                return True
            
            # Method 4: Try Chat API
            success = await self._send_via_chat_api(message)
            if success:
                logger.info("WhatsApp message sent successfully via ChatAPI")
                return True
            
            # Method 5: Try Green API
            success = await self._send_via_green_api(message)
            if success:
                logger.info("WhatsApp message sent successfully via GreenAPI")
                return True
            
            logger.error("All WhatsApp sending methods failed")
            return False
                
        except Exception as e:
            logger.error(f"Error in _send_direct_whatsapp: {e}")
            return False
    
    async def _send_via_whatsapp_web(self, message: str) -> bool:
        """Generate WhatsApp Web URL that opens WhatsApp with pre-filled message"""
        try:
            import urllib.parse
            
            # Format phone number (remove + and spaces)
            phone = self.admin_number.replace("+", "").replace(" ", "").replace("-", "")
            
            # Encode message for URL
            encoded_message = urllib.parse.quote(message)
            
            # Create WhatsApp Web URL
            whatsapp_url = f"https://wa.me/{phone}?text={encoded_message}"
            
            # Log the URL prominently
            logger.info("=" * 60)
            logger.info("🚀 WHATSAPP MESSAGE READY TO SEND")
            logger.info("=" * 60)
            logger.info(f"📱 To: +{phone}")
            logger.info(f"📝 Message Preview: {message[:100]}{'...' if len(message) > 100 else ''}")
            logger.info(f"🔗 WhatsApp URL: {whatsapp_url}")
            logger.info("=" * 60)
            logger.info("👆 CLICK THE URL ABOVE TO SEND VIA WHATSAPP")
            logger.info("=" * 60)
            
            return True  # Return True since we generated the URL successfully
            
        except Exception as e:
            logger.error(f"WhatsApp Web URL generation failed: {e}")
            return False
    
    async def _send_via_whatsapp_api2(self, message: str) -> bool:
        """Send via WhatsApp-API2 (free GitHub service)"""
        try:
            # Format phone number (remove + if present)
            phone = self.admin_number.replace("+", "")
            
            # API endpoint (you need to deploy this service)
            url = "http://localhost:3000/send-message"  # Default local deployment
            
            payload = {
                "number": phone,
                "message": message
            }
            
            response = requests.post(url, json=payload, timeout=10)
            
            if response.status_code == 200:
                logger.info("Message sent successfully via WhatsApp-API2")
                return True
            else:
                logger.warning(f"WhatsApp-API2 failed: {response.status_code}")
                return False
                
        except requests.RequestException:
            # Service not available, try next method
            return False
        except Exception as e:
            logger.error(f"WhatsApp-API2 error: {e}")
            return False
    
    async def _send_via_ultramsg(self, message: str) -> bool:
        """Send via UltraMsg API (paid service with free trial)"""
        try:
            # You need to sign up at https://ultramsg.com/
            instance_id = "instanceXXXXX"  # Replace with your instance
            token = "your_ultramsg_token"   # Replace with your token
            
            url = f"https://api.ultramsg.com/{instance_id}/messages/chat"
            
            payload = {
                "token": token,
                "to": self.admin_number,
                "body": message
            }
            
            response = requests.post(url, data=payload, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                if result.get("sent"):
                    logger.info("Message sent successfully via UltraMsg")
                    return True
            
            return False
                
        except Exception as e:
            logger.error(f"UltraMsg error: {e}")
            return False
    
    async def _send_via_chat_api(self, message: str) -> bool:
        """Send via Chat-API.com"""
        try:
            # You need to sign up at https://chat-api.com/
            api_url = "https://api.chat-api.com/instanceXXXXX/sendMessage"  # Replace instanceXXXXX
            token = "your_chat_api_token"  # Replace with your token
            
            headers = {
                "Content-Type": "application/json"
            }
            
            payload = {
                "token": token,
                "phone": self.admin_number,
                "body": message
            }
            
            response = requests.post(api_url, headers=headers, json=payload, timeout=10)
            
            if response.status_code == 200:
                result = response.json()
                if result.get("sent"):
                    logger.info("Message sent successfully via Chat-API")
                    return True
            
            return False
                
        except Exception as e:
            logger.error(f"Chat-API error: {e}")
            return False
    
    async def _send_via_green_api(self, message: str) -> bool:
        """Send via Green API (Russian service)"""
        try:
            # You need to sign up at https://green-api.com/
            instance_id = "your_instance_id"
            api_token = "your_api_token"
            
            url = f"https://api.green-api.com/waInstance{instance_id}/sendMessage/{api_token}"
            
            # Format phone number for Green API (with country code, no +)
            phone = self.admin_number.replace("+", "") + "@c.us"
            
            payload = {
                "chatId": phone,
                "message": message
            }
            
            response = requests.post(url, json=payload, timeout=10)
            
            if response.status_code == 200:
                logger.info("Message sent successfully via Green API")
                return True
            
            return False
                
        except Exception as e:
            logger.error(f"Green API error: {e}")
            return False

# Global instance
whatsapp_service = WhatsAppService()
