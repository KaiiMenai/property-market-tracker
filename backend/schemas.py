from pydantic import BaseModel
from typing import List

class PriceHistoryBase(BaseModel):
    price: int
    date_logged: str

class PriceHistoryCreate(PriceHistoryBase):
    pass

class PriceHistory(PriceHistoryBase):
    id: int
    property_id: int

    class Config:
        from_attributes = True

class PropertyBase(BaseModel):
    title: str
    city: str
    bedrooms: int
    bathrooms: int

class PropertyCreate(PropertyBase):
    pass

class Property(PropertyBase):
    id: int
    prices: List[PriceHistory] = []

    class Config:
        from_attributes = True

class MarketAnalytics(BaseModel):
    city: str
    average_price: float
    total_listings: int