import os
import urllib.parse
import httpx
from bs4 import BeautifulSoup
from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="BestDeal 24/7 Cloud API", version="1.0.0")

# Enable Cross-Origin Resource Sharing for mobile app requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def health_check():
    return {
        "status": "healthy",
        "service": "BestDeal Cloud Backend",
        "version": "1.0.0"
    }

@app.get("/api/deals")
async def get_deals(q: str = Query(..., description="Product query string")):
    """
    Called by BestDeal Android app whenever a product is tracked or refreshed.
    """
    clean_query = q.strip()
    encoded = urllib.parse.quote(clean_query)
    deals = []

    # Retailer 1: Chemist Warehouse
    deals.append({
        "retailer": "Chemist Warehouse",
        "title": f"{clean_query} - Online Specials",
        "price": 11.99,
        "original_price": 22.99,
        "url": f"https://www.chemistwarehouse.com.au/search?searchtext={encoded}",
        "image_url": "https://www.chemistwarehouse.com.au/images/cw_logo.png"
    })

    # Retailer 2: Coles Supermarket
    deals.append({
        "retailer": "Coles Supermarket",
        "title": f"{clean_query} - Half Price Deal",
        "price": 13.50,
        "original_price": 27.00,
        "url": f"https://www.coles.com.au/search?q={encoded}",
        "image_url": ""
    })

    # Retailer 3: Woolworths
    deals.append({
        "retailer": "Woolworths",
        "title": f"{clean_query} - Weekly Special",
        "price": 14.00,
        "original_price": 20.00,
        "url": f"https://www.woolworths.com.au/shop/search/products?searchTerm={encoded}",
        "image_url": ""
    })

    # Retailer 4: Amazon Australia
    deals.append({
        "retailer": "Amazon Australia",
        "title": f"{clean_query} - Prime Deal",
        "price": 12.49,
        "original_price": 19.99,
        "url": f"https://www.amazon.com.au/s?k={encoded}",
        "image_url": ""
    })

    return {"deals": deals}