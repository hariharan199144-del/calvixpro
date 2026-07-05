from sqlalchemy.orm import Session
from app.models.health_profile import HealthProfile
from app.schemas.health_profile import HealthProfileCreate

def calculate_bmi(height_cm:float, weight_kg:float)->float:
    h=height_cm/100; return round(weight_kg/(h*h),2)
def get_health_profile_by_user_id(db:Session,user_id:int): return db.query(HealthProfile).filter(HealthProfile.user_id==user_id).first()
def create_or_update_health_profile(db:Session,user_id:int,profile:HealthProfileCreate):
    bmi=calculate_bmi(profile.height_cm,profile.weight_kg); obj=get_health_profile_by_user_id(db,user_id)
    if obj:
        for k,v in profile.model_dump().items(): setattr(obj,k,v)
        obj.bmi=bmi
    else:
        obj=HealthProfile(user_id=user_id,bmi=bmi,**profile.model_dump()); db.add(obj)
    db.commit(); db.refresh(obj); return obj
