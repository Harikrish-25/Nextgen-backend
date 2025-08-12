from fastapi import APIRouter
from typing import List, Dict, Any
from app.utils.logger import logger

router = APIRouter(prefix="/api/products", tags=["Products"])

# Static product data (hardcoded - no database)
PRODUCTS_DATA = {
    "organic_vegetables": [
        {
            "id": "ov001",
            "name": "Organic Tomatoes",
            "category": "Vegetables",
            "price": 80.0,
            "unit": "kg",
            "description": "Fresh organic tomatoes",
            "in_stock": True,
            "image": "/images/organic-tomatoes.jpg"
        },
        {
            "id": "ov002",
            "name": "Organic Spinach",
            "category": "Vegetables",
            "price": 60.0,
            "unit": "kg",
            "description": "Fresh organic spinach leaves",
            "in_stock": True,
            "image": "/images/organic-spinach.jpg"
        },
        {
            "id": "ov003",
            "name": "Organic Carrots",
            "category": "Vegetables",
            "price": 70.0,
            "unit": "kg",
            "description": "Fresh organic carrots",
            "in_stock": True,
            "image": "/images/organic-carrots.jpg"
        }
    ],
    "organic_fruits": [
        {
            "id": "of001",
            "name": "Organic Apples",
            "category": "Fruits",
            "price": 180.0,
            "unit": "kg",
            "description": "Fresh organic apples",
            "in_stock": True,
            "image": "/images/organic-apples.jpg"
        },
        {
            "id": "of002",
            "name": "Organic Bananas",
            "category": "Fruits",
            "price": 60.0,
            "unit": "dozen",
            "description": "Fresh organic bananas",
            "in_stock": True,
            "image": "/images/organic-bananas.jpg"
        }
    ],
    "dairy_products": [
        {
            "id": "dp001",
            "name": "Organic Milk",
            "category": "Dairy",
            "price": 80.0,
            "unit": "liter",
            "description": "Fresh organic milk",
            "in_stock": True,
            "image": "/images/organic-milk.jpg"
        },
        {
            "id": "dp002",
            "name": "Organic Yogurt",
            "category": "Dairy",
            "price": 120.0,
            "unit": "500g",
            "description": "Fresh organic yogurt",
            "in_stock": True,
            "image": "/images/organic-yogurt.jpg"
        }
    ]
}

@router.get("/", response_model=Dict[str, List[Dict[str, Any]]])
async def get_all_products():
    """Get all available products (static data)"""
    logger.info("Products data requested")
    return PRODUCTS_DATA

@router.get("/category/{category}")
async def get_products_by_category(category: str):
    """Get products by category"""
    logger.info(f"Products requested for category: {category}")
    
    if category in PRODUCTS_DATA:
        return {"category": category, "products": PRODUCTS_DATA[category]}
    else:
        return {"category": category, "products": []}

@router.get("/product/{product_id}")
async def get_product_by_id(product_id: str):
    """Get specific product by ID"""
    logger.info(f"Product requested by ID: {product_id}")
    
    # Search through all categories
    for category, products in PRODUCTS_DATA.items():
        for product in products:
            if product["id"] == product_id:
                return product
    
    return {"error": "Product not found"}
