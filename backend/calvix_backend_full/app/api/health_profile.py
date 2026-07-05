from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.api.auth import get_current_user
from app.database.database import get_db
from app.models.user import User
from app.schemas.health_profile import HealthProfileCreate,HealthProfileResponse
from app.services.health_profile_service import create_or_update_health_profile,get_health_profile_by_user_id
router=APIRouter(prefix='/health-profile',tags=['Health Profile'])
@router.post('/',response_model=HealthProfileResponse)
def create_profile(profile:HealthProfileCreate,db:Session=Depends(get_db),current_user:User=Depends(get_current_user)): return create_or_update_health_profile(db,current_user.id,profile)
@router.get('/',response_model=HealthProfileResponse)
def get_profile(db:Session=Depends(get_db),current_user:User=Depends(get_current_user)):
    p=get_health_profile_by_user_id(db,current_user.id)
    if not p: raise HTTPException(status_code=404,detail='Health profile not found')
    return p
