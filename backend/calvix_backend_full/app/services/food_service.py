from sqlalchemy.orm import Session
from app.models.food import Food
from app.schemas.food import FoodCreate

DEMO_FOODS = [
    FoodCreate(name='Banana', category='Fruit', calories=105, protein=1.3, carbohydrates=27, fat=0.4, fiber=3.1, sugar=14.4, sodium=1),
    FoodCreate(name='Apple', category='Fruit', calories=95, protein=0.5, carbohydrates=25, fat=0.3, fiber=4.4, sugar=19, sodium=2),
    FoodCreate(name='Chicken Breast', category='Meat', calories=165, protein=31, carbohydrates=0, fat=3.6, fiber=0, sugar=0, sodium=74),
    FoodCreate(name='Brown Rice', category='Grain', calories=111, protein=2.6, carbohydrates=23, fat=0.9, fiber=1.8, sugar=0.4, sodium=5),
    FoodCreate(name='Greek Yogurt', category='Dairy', calories=100, protein=10, carbohydrates=6, fat=4, fiber=0, sugar=4, sodium=36),
    FoodCreate(name='Spinach', category='Vegetable', calories=23, protein=2.9, carbohydrates=3.6, fat=0.4, fiber=2.2, sugar=0.4, sodium=79),
]


def _model_data(food: FoodCreate):
    return {k: v for k, v in food.model_dump(exclude_unset=True).items() if hasattr(Food, k)}


def create_food(db:Session,food:FoodCreate):
    obj=Food(**_model_data(food)); db.add(obj); db.commit(); db.refresh(obj); return obj


def upsert_food_by_fdc_id(db:Session,food:FoodCreate):
    obj=db.query(Food).filter(Food.fdc_id==food.fdc_id).first() if food.fdc_id else None
    if obj:
        for k,v in _model_data(food).items(): setattr(obj,k,v)
        db.commit(); db.refresh(obj); return obj
    return create_food(db,food)


def seed_demo_foods_if_empty(db:Session):
    if db.query(Food).count() > 0:
        return []
    created = []
    for food in DEMO_FOODS:
        created.append(create_food(db, food))
    return created


def get_all_foods(db:Session,skip:int=0,limit:int=50):
    seed_demo_foods_if_empty(db)
    return db.query(Food).offset(skip).limit(limit).all()


def search_foods(db:Session,name:str,limit:int=50):
    seed_demo_foods_if_empty(db)
    return db.query(Food).filter(Food.name.ilike(f"%{name}%")).limit(limit).all()


def get_food_by_id(db:Session,food_id:int): return db.query(Food).filter(Food.id==food_id).first()
