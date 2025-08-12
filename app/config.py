import os
from dotenv import load_dotenv

load_dotenv()

# Simple configuration without Pydantic complications
class Config:
    # WhatsApp Configuration
    WHATSAPP_API_TOKEN = os.getenv("WHATSAPP_API_TOKEN", "")
    WHATSAPP_PHONE_NUMBER = os.getenv("WHATSAPP_PHONE_NUMBER", "")
    ADMIN_WHATSAPP_NUMBER = os.getenv("ADMIN_WHATSAPP_NUMBER", "7904544829")
    
    # API Configuration
    SECRET_KEY = os.getenv("SECRET_KEY", "fallback-secret-key")
    CORS_ORIGINS = [
        "http://localhost:3000",
        "http://localhost:3001", 
        "http://localhost:5173",
        "http://localhost:5174",  # Vite alternate port
    ]
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    # Rate Limiting (increased for testing)
    RATE_LIMIT_REQUESTS = int(os.getenv("RATE_LIMIT_REQUESTS", "100"))
    RATE_LIMIT_WINDOW = int(os.getenv("RATE_LIMIT_WINDOW", "60"))
    
    # Properties for compatibility
    @property
    def whatsapp_api_token(self):
        return self.WHATSAPP_API_TOKEN
    
    @property
    def whatsapp_phone_number(self):
        return self.WHATSAPP_PHONE_NUMBER
    
    @property
    def admin_whatsapp_number(self):
        return self.ADMIN_WHATSAPP_NUMBER
    
    @property
    def secret_key(self):
        return self.SECRET_KEY
    
    @property
    def cors_origins(self):
        return self.CORS_ORIGINS
    
    @property
    def log_level(self):
        return self.LOG_LEVEL
        
    @property
    def rate_limit_requests(self):
        return self.RATE_LIMIT_REQUESTS
        
    @property
    def rate_limit_window(self):
        return self.RATE_LIMIT_WINDOW

# Create instance
settings = Config()
