from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.api.auth import get_current_user
from app.database.database import get_db
from app.models.user import User
from app.schemas.common import DailySummary, FoodRecommendation, MealPlanResponse, ChatRequest, ChatResponse
from app.services.recommendation_service import (
    daily_summary,
    food_recommendations,
    generate_meal_plan,
    chat_response,
    create_reminder_notifications,
    get_user_notifications,
)

router = APIRouter(tags=['Calvix AI Features'])


@router.get('/recommendations/daily-summary', response_model=DailySummary)
def summary(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    s = daily_summary(db, current_user.id)
    if not s:
        raise HTTPException(status_code=404, detail='Create health profile first')
    return s


@router.get('/recommendations/foods', response_model=List[FoodRecommendation])
def foods(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    r = food_recommendations(db, current_user.id)
    if r is None:
        raise HTTPException(status_code=404, detail='Create health profile first')
    return r


@router.post('/meal-plans/generate', response_model=MealPlanResponse)
def meal(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    p = generate_meal_plan(db, current_user.id)
    if not p:
        raise HTTPException(status_code=404, detail='Create health profile first')
    return p


@router.post('/chat/', response_model=ChatResponse)
def chat(data: ChatRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    return {'response': chat_response(db, current_user.id, data.message)}


@router.get('/notifications/')
def notifications(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    items = get_user_notifications(db, current_user.id)
    return [
        {
            'id': item.id,
            'title': item.title,
            'message': item.message,
            'is_read': item.is_read,
            'created_at': item.created_at.isoformat() if item.created_at else None,
        }
        for item in items
    ]


@router.post('/notifications/reminders')
def create_notifications(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    items = create_reminder_notifications(db, current_user.id)
    return [
        {
            'id': item.id,
            'title': item.title,
            'message': item.message,
            'is_read': item.is_read,
            'created_at': item.created_at.isoformat() if item.created_at else None,
        }
        for item in items
    ]
