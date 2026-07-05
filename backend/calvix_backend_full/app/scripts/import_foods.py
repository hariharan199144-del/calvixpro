from app.database.database import SessionLocal
from app.schemas.food import FoodCreate
from app.services.food_service import upsert_food_by_fdc_id
from app.scripts.usda_client import search_usda_foods
MAP={'Energy':'calories','Protein':'protein','Carbohydrate, by difference':'carbohydrates','Total lipid (fat)':'fat','Fiber, total dietary':'fiber','Total Sugars':'sugar','Sodium, Na':'sodium'}
def extract(raw):
    vals={}; nutrients={}
    for n in raw.get('foodNutrients',[]):
        name=n.get('nutrientName'); val=n.get('value'); unit=n.get('unitName')
        if name: nutrients[name]={'value':val,'unit':unit}
        if name in MAP: vals[MAP[name]]=val
    return FoodCreate(fdc_id=raw.get('fdcId'),name=raw.get('description','Unknown Food'),category=raw.get('foodCategory'),nutrients=nutrients,diet_type='unknown',disease_tags='',**vals)
def import_foods():
    db=SessionLocal(); terms=['rice','wheat','banana','apple','mango','spinach','tomato','potato','egg','milk','chicken','fish','lentils','beans','oats','almonds']
    try:
        total=0
        for t in terms:
            print('Downloading:',t)
            for raw in search_usda_foods(t,25): upsert_food_by_fdc_id(db,extract(raw)); total+=1
        print(f'✅ Imported/updated {total} food records')
    finally: db.close()
if __name__=='__main__': import_foods()
