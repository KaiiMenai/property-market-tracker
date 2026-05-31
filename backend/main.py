from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import func
from typing import List

from backend.database import get_db
from backend.models import Property, PriceHistory
from backend.schemas import Property as PropertySchema, PropertyCreate, MarketAnalytics

app = FastAPI(
    title="Property Market Tracker API",
    description="Backend API for querying real estate listings and market trends.",
    version="1.0.0"
)

@app.get("/properties", response_model=List[PropertySchema], tags=["Listings"])
def read_properties(city: str = None, db: Session = Depends(get_db)):
    query = db.query(Property)
    if city:
        query = query.filter(Property.city.ilike(city))
    return query.all()

@app.post("/properties", response_model=PropertySchema, tags=["Listings"])
def create_property(property_data: PropertyCreate, db: Session = Depends(get_db)):
    new_property = Property(
        title=property_data.title,
        city=property_data.city,
        bedrooms=property_data.bedrooms,
        bathrooms=property_data.bathrooms
    )
    db.add(new_property)
    db.commit()
    db.refresh(new_property)
    return new_property

@app.delete("/properties/{property_id}", tags=["Listings"])
def delete_property(property_id: int, db: Session = Depends(get_db)):
    target = db.query(Property).filter(Property.id == property_id).first()
    if not target:
        raise HTTPException(status_code=404, detail="Property record not found")
    db.delete(target)
    db.commit()
    return {"message": f"Successfully deleted property ID {property_id}."}

@app.get("/analytics/summary", response_model=List[MarketAnalytics], tags=["Analytics"])
def get_market_summary(db: Session = Depends(get_db)):
    subquery = (
        db.query(PriceHistory.property_id, PriceHistory.price)
        .order_by(PriceHistory.date_logged.desc())
        .subquery()
    )
    results = (
        db.query(
            Property.city,
            func.avg(subquery.c.price).label("average_price"),
            func.count(Property.id).label("total_listings")
        )
        .join(subquery, Property.id == subquery.c.property_id)
        .group_by(Property.city)
        .all()
    )
    return [
        MarketAnalytics(city=r.city, average_price=round(r.average_price, 2), total_listings=r.total_listings) 
        for r in results
    ]