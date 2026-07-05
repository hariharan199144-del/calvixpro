from sqlalchemy import Column, Integer, String, Float, DateTime, JSON
from sqlalchemy.sql import func
from app.database.database import Base

class Food(Base):
    __tablename__ = "foods"
    id = Column(Integer, primary_key=True, index=True)
    fdc_id = Column(Integer, unique=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    category = Column(String(150))
    calories = Column(Float)
    protein = Column(Float)
    carbohydrates = Column(Float)
    fat = Column(Float)
    fiber = Column(Float)
    sugar = Column(Float)
    sodium = Column(Float)
    nutrients = Column(JSON)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
