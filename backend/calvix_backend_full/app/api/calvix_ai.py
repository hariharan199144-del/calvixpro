from fastapi import APIRouter, Depends
from pydantic import BaseModel
from typing import Optional, List
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.api.auth import get_current_user
from app.models.user import User
from app.services.calvix_ml_service import generate_calvix_ai_response


router = APIRouter(
    prefix="/calvix-ai",
    tags=["Calvix AI Engine"]
)


class CalvixAIRequest(BaseModel):
    age: int
    gender: str
    height_cm: float
    weight_kg: float
    activity_level: str
    goal: str
    medical_conditions: Optional[List[str]] = []
    allergies: Optional[List[str]] = []
    food_preference: Optional[str] = "mixed"


@router.post("/generate")
def generate_ai_plan(
    request: CalvixAIRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    user_profile = {
        # Backend names
        "age": request.age,
        "gender": request.gender,
        "height_cm": request.height_cm,
        "weight_kg": request.weight_kg,
        "activity_level": request.activity_level,
        "goal": request.goal,
        "medical_conditions": request.medical_conditions,
        "allergies": request.allergies,
        "food_preference": request.food_preference,
        "user_id": current_user.id,

        # ML model expected names
        "height": request.height_cm,
        "weight": request.weight_kg,
        "conditions": request.medical_conditions,
        "preference": request.food_preference
    }

    return generate_calvix_ai_response(user_profile)