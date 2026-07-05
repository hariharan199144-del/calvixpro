import requests
from app.core.config import settings

def search_usda_foods(query:str,page_size:int=25):
    if not settings.USDA_API_KEY: raise ValueError('USDA_API_KEY missing in .env')
    r=requests.get('https://api.nal.usda.gov/fdc/v1/foods/search',params={'api_key':settings.USDA_API_KEY,'query':query,'pageSize':page_size},timeout=30)
    r.raise_for_status(); return r.json().get('foods',[])
