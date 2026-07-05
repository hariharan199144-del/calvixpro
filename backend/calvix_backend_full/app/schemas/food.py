from typing import Optional, Dict, Any
from pydantic import BaseModel
class FoodCreate(BaseModel):
    fdc_id:Optional[int]=None; name:str; category:Optional[str]=None
    calories:Optional[float]=None; protein:Optional[float]=None; carbohydrates:Optional[float]=None; fat:Optional[float]=None; fiber:Optional[float]=None; sugar:Optional[float]=None; sodium:Optional[float]=None
    nutrients:Optional[Dict[str,Any]]=None; diet_type:Optional[str]=None; disease_tags:Optional[str]=None
class FoodResponse(FoodCreate):
    id:int
    class Config: from_attributes=True
