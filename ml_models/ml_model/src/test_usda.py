import os
from dotenv import load_dotenv

from usda_api import build_food_database

load_dotenv()

API_KEY = os.getenv("USDA_API_KEY")

if not API_KEY:
    raise ValueError("USDA_API_KEY is missing from .env")

build_food_database(API_KEY)