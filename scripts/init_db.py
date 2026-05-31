import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from backend.database import engine, SessionLocal
from backend.models import Base, Property, PriceHistory

def initialize_and_seed():
    print("🔨 Creating database tables...")
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    if db.query(Property).count() > 0:
        print("✅ Database already has data. Skipping seed phase.")
        db.close()
        return

    print("🌱 Seeding initial mock data...")
    p1 = Property(title="Modern Downtown Apartment", city="Dublin", bedrooms=2, bathrooms=1)
    p2 = Property(title="Spacious Suburban Family House", city="Galway", bedrooms=4, bathrooms=3)
    p3 = Property(title="Cozy Seaside Cottage", city="Cork", bedrooms=1, bathrooms=1)
    
    db.add_all([p1, p2, p3])
    db.commit()

    prices = [
        PriceHistory(property_id=p1.id, price=320000, date_logged="2026-01-15"),
        PriceHistory(property_id=p1.id, price=325000, date_logged="2026-03-01"),
        PriceHistory(property_id=p1.id, price=318000, date_logged="2026-05-30"),

        PriceHistory(property_id=p2.id, price=450000, date_logged="2026-01-10"),
        PriceHistory(property_id=p2.id, price=465000, date_logged="2026-05-28"),

        PriceHistory(property_id=p3.id, price=210000, date_logged="2026-02-20"),
        PriceHistory(property_id=p3.id, price=215000, date_logged="2026-05-29"),
    ]
    
    db.add_all(prices)
    db.commit()
    db.close()
    print("🎉 Database successfully initialized and seeded!")

if __name__ == "__main__":
    initialize_and_seed()