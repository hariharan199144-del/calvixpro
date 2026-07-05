from typing import List
from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.api.auth import get_current_user
from app.database.database import get_db
from app.schemas.food import FoodResponse
from app.services.food_service import get_all_foods,search_foods,get_food_by_id
router=APIRouter(prefix='/foods',tags=['Foods'])
@router.get('/',response_model=List[FoodResponse])
def list_foods(skip:int=0,limit:int=50,db:Session=Depends(get_db),_=Depends(get_current_user)): return get_all_foods(db,skip,limit)
@router.get('/search',response_model=List[FoodResponse])
def search_food(name:str,db:Session=Depends(get_db),_=Depends(get_current_user)): return search_foods(db,name)
@router.get('/{food_id}',response_model=FoodResponse)
def get_food(food_id:int,db:Session=Depends(get_db),_=Depends(get_current_user)):
    f=get_food_by_id(db,food_id)
    if not f: raise HTTPException(status_code=404,detail='Food not found')
    return f
