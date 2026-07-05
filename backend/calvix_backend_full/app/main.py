from app.api.calvix_ai import router as calvix_ai_router
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.auth import router as auth_router
from app.api.health_profile import router as health_profile_router
from app.api.food import router as food_router
from app.api.ai_features import router as ai_features_router

app = FastAPI(title='Calvix AI Nutrition & Health Assistant', description='AI-powered personalized nutrition and health recommendation platform', version='1.0.0')
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        'http://localhost:5173',
        'http://127.0.0.1:5173',
        'http://localhost:3000',
        'http://127.0.0.1:3000',
    ],
    allow_origin_regex=r'https://.*\.vercel\.app',
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)
app.include_router(auth_router)
app.include_router(health_profile_router)
app.include_router(food_router)
app.include_router(ai_features_router)
app.include_router(calvix_ai_router)
@app.get('/')
async def root(): return {'application':'Calvix','status':'Running','version':'1.0.0','developer':'Hari Haran'}
@app.get('/health')
async def health(): return {'status':'Healthy','database':'Connected','ai_engine':'Rule-based MVP active','version':'1.0.0'}
