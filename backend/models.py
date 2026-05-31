from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

class Property(Base):
    __tablename__ = "properties"

    id = Column(Integer, primary key=True, index=True)
    title = Column(String, nullable=False)
    city = Column(String, nullable=False, index=True)
    bedrooms = Column(Integer, nullable=False)
    bathrooms = Column(Integer, nullable=False)

    # Relationship linking to price history
    prices = relationship("PriceHistory", back_populates="property", cascade="all, delete-orphan")


class PriceHistory(Base):
    __tablename__ = "price_history"

    id = Column(Integer, primary key=True, index=True)
    property_id = Column(Integer, ForeignKey("properties.id"), nullable=False)
    price = Column(Integer, nullable=False)
    date_logged = Column(String, nullable=False) # Format: YYYY-MM-DD

    # Relationship linking back to the parent property
    property = relationship("Property", back_populates="prices")