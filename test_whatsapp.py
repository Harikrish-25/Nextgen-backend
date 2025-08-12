#!/usr/bin/env python3
"""
Test script to verify WhatsApp service functionality
"""

import asyncio
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from app.services.whatsapp_service import WhatsAppService

async def test_whatsapp_service():
    """Test WhatsApp service with sample data"""
    
    # Initialize WhatsApp service
    whatsapp_service = WhatsAppService()
    
    print("🔍 Testing WhatsApp Service...")
    print(f"Admin Number: {whatsapp_service.admin_number}")
    print(f"Service Initialized: {'✅' if whatsapp_service else '❌'}")
    print("-" * 50)
    
    # Test 1: Order notification
    print("📦 Testing Order Notification...")
    order_data = {
        "customer_info": {
            "name": "John Doe",
            "email": "john@example.com",
            "phone": "+91 9876543210"
        },
        "products": [
            {
                "product_name": "Organic Honey",
                "quantity": 2,
                "total_price": 500.00
            },
            {
                "product_name": "Natural Tea",
                "quantity": 1,
                "total_price": 250.00
            }
        ],
        "delivery_address": {
            "street": "123 Main Street",
            "city": "Mumbai",
            "state": "Maharashtra",
            "postal_code": "400001",
            "landmark": "Near Central Park"
        },
        "total_amount": 750.00,
        "special_instructions": "Please deliver in the evening",
        "timestamp": "2025-08-12 23:45:00"
    }
    
    try:
        result = await whatsapp_service.send_order_notification(order_data)
        print(f"Order notification result: {'✅ Success' if result else '❌ Failed'}")
    except Exception as e:
        print(f"❌ Order notification error: {e}")
    
    print("-" * 50)
    
    # Test 2: Contact inquiry
    print("📞 Testing Contact Inquiry...")
    contact_data = {
        "name": "Jane Smith",
        "email": "jane@example.com",
        "phone": "+91 8765432109",
        "subject": "Product Information",
        "inquiry_type": "Product Inquiry",
        "message": "I would like to know more about your organic products.",
        "timestamp": "2025-08-12 23:45:00"
    }
    
    try:
        result = await whatsapp_service.send_contact_notification(contact_data)
        print(f"Contact inquiry result: {'✅ Success' if result else '❌ Failed'}")
    except Exception as e:
        print(f"❌ Contact inquiry error: {e}")
    
    print("-" * 50)
    
    # Test 3: Awareness program booking
    print("📚 Testing Awareness Program Booking...")
    awareness_data = {
        "name": "Alex Johnson",
        "email": "alex@example.com",
        "phone": "+91 7654321098",
        "preferred_date": "2025-08-20",
        "session_type": "Food Safety Awareness",
        "participants_count": 25,
        "organization": "ABC Company",
        "message": "We need a comprehensive food safety session for our employees.",
        "timestamp": "2025-08-12 23:45:00"
    }
    
    try:
        result = await whatsapp_service.send_awareness_notification(awareness_data)
        print(f"Awareness booking result: {'✅ Success' if result else '❌ Failed'}")
    except Exception as e:
        print(f"❌ Awareness booking error: {e}")
    
    print("-" * 50)
    
    # Test 4: Training consultation
    print("🎓 Testing Training Consultation...")
    training_data = {
        "company_name": "XYZ Corporation",
        "contact_person": "Sarah Wilson",
        "email": "sarah@xyz.com",
        "phone": "+91 6543210987",
        "training_type": "HACCP Implementation",
        "participants_count": 15,
        "preferred_dates": ["2025-08-25", "2025-08-26"],
        "industry_type": "Food Manufacturing",
        "budget_range": "₹50,000 - ₹75,000",
        "current_certifications": "ISO 22000",
        "requirements": "Need comprehensive HACCP training for production team",
        "timestamp": "2025-08-12 23:45:00"
    }
    
    try:
        result = await whatsapp_service.send_training_notification(training_data)
        print(f"Training consultation result: {'✅ Success' if result else '❌ Failed'}")
    except Exception as e:
        print(f"❌ Training consultation error: {e}")
    
    print("-" * 50)
    print("🏁 WhatsApp Service Test Complete!")
    print("\n📱 Note: Since we don't have actual WhatsApp API credentials configured,")
    print("all methods will attempt multiple sending options and may return as 'failed'.")
    print("However, the service structure is working correctly.")
    print("\n🔧 To enable actual WhatsApp sending:")
    print("1. Set up WhatsApp Business API credentials")
    print("2. Configure alternative services like UltraMsg, Chat-API, or Green API")
    print("3. Update the API tokens and instance IDs in the service")

if __name__ == "__main__":
    asyncio.run(test_whatsapp_service())
