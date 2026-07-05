from sqlalchemy import Column, Integer, String, Float, Text, ForeignKey, Date, DateTime, JSON, Boolean
from sqlalchemy.sql import func
from app.database.database import Base

class Disease(Base):
    __tablename__ = "diseases"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(150), unique=True, index=True, nullable=False)
    description = Column(Text)
    general_guidance = Column(Text)

class DiseaseFoodRule(Base):
    __tablename__ = "disease_food_rules"
    id = Column(Integer, primary_key=True, index=True)
    disease_name = Column(String(150), index=True, nullable=False)
    food_name = Column(String(255), nullable=False)
    rule_type = Column(String(30), nullable=False)
    reason = Column(Text)

class Recipe(Base):
    __tablename__ = "recipes"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, index=True)
    ingredients = Column(JSON)
    steps = Column(Text)
    cuisine_type = Column(String(100))
    diet_type = Column(String(50))
    calories = Column(Float)
    protein = Column(Float)
    carbohydrates = Column(Float)
    fat = Column(Float)
    prep_time_minutes = Column(Integer)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class MealPlan(Base):
    __tablename__ = "meal_plans"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    plan_type = Column(String(50), default="daily")
    total_calories = Column(Float)
    total_protein = Column(Float)
    total_carbohydrates = Column(Float)
    total_fat = Column(Float)
    meals = Column(JSON)
    notes = Column(String(1000))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class WaterLog(Base):
    __tablename__ = "water_logs"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    log_date = Column(Date, nullable=False)
    amount_ml = Column(Float, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class WeightLog(Base):
    __tablename__ = "weight_logs"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    log_date = Column(Date, nullable=False)
    weight_kg = Column(Float, nullable=False)
    note = Column(String(500))
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class ChatHistory(Base):
    __tablename__ = "chat_history"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    role = Column(String(30), nullable=False)
    message = Column(Text, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class Notification(Base):
    __tablename__ = "notifications"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    title = Column(String(255), nullable=False)
    message = Column(String(1000), nullable=False)
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

class MedicalReport(Base):
    __tablename__ = "medical_reports"
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    file_name = Column(String(255))
    file_path = Column(String(500))
    extracted_text = Column(Text)
    extracted_values = Column(JSON)
    ai_summary = Column(Text)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
