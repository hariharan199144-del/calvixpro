from datetime import date
from typing import Optional, Dict, Any, List
from pydantic import BaseModel
class DailySummary(BaseModel):
    bmi:float; bmi_category:str; estimated_daily_calories:float; protein_goal_g:float; water_goal_ml:float; notes:List[str]
class FoodRecommendation(BaseModel):
    name:str; reason:str; calories:Optional[float]=None; protein:Optional[float]=None
class MealPlanResponse(BaseModel):
    id:Optional[int]=None; user_id:int; plan_type:str; total_calories:Optional[float]=None; total_protein:Optional[float]=None; total_carbohydrates:Optional[float]=None; total_fat:Optional[float]=None; meals:Dict[str,Any]; notes:Optional[str]=None
    class Config: from_attributes=True
class WaterLogCreate(BaseModel): log_date:date; amount_ml:float
class WeightLogCreate(BaseModel): log_date:date; weight_kg:float; note:Optional[str]=None
class ChatRequest(BaseModel): message:str
class ChatResponse(BaseModel): response:str
