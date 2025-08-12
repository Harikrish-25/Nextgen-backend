from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional

class ProductItem(BaseModel):
    product_id: str = Field(..., description="Product identifier")
    product_name: str = Field(..., description="Product name")
    quantity: int = Field(..., gt=0, description="Quantity ordered")
    unit_price: float = Field(..., gt=0, description="Unit price")
    total_price: float = Field(..., gt=0, description="Total price for this item")

class CustomerInfo(BaseModel):
    name: str = Field(..., min_length=2, max_length=100, description="Customer name")
    email: EmailStr = Field(..., description="Customer email")
    phone: str = Field(..., min_length=10, max_length=15, description="Customer phone")

class DeliveryAddress(BaseModel):
    street: str = Field(..., min_length=5, max_length=200, description="Street address")
    city: str = Field(..., min_length=2, max_length=50, description="City")
    state: str = Field(..., min_length=2, max_length=50, description="State")
    postal_code: str = Field(..., min_length=5, max_length=10, description="Postal code")
    landmark: Optional[str] = Field(None, max_length=100, description="Landmark")

class OrderRequest(BaseModel):
    customer_info: CustomerInfo
    products: List[ProductItem] = Field(..., min_items=1, description="List of ordered products")
    total_amount: float = Field(..., gt=0, description="Total order amount")
    delivery_address: DeliveryAddress
    special_instructions: Optional[str] = Field(None, max_length=500, description="Special delivery instructions")
