from typing import Optional
from pydantic import BaseModel
class HealthProfileCreate(BaseModel):
    age:int; gender:str; height_cm:float; weight_kg:float
    activity_level:Optional[str]=None; goal:Optional[str]=None; medical_conditions:Optional[str]=None; allergies:Optional[str]=None; food_preference:Optional[str]=None
class HealthProfileResponse(HealthProfileCreate):
    id:int; user_id:int; bmi:float
    class Config: from_attributes=True
