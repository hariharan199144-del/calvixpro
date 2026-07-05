from fastapi import APIRouter,Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer,OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.core.security import verify_password,create_access_token,decode_access_token
from app.database.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate,UserResponse,Token
from app.services.user_service import get_user_by_email,create_user
router=APIRouter(prefix='/auth',tags=['Authentication']); oauth2_scheme=OAuth2PasswordBearer(tokenUrl='/auth/login')
@router.post('/register',response_model=UserResponse,status_code=status.HTTP_201_CREATED)
def register_user(user:UserCreate,db:Session=Depends(get_db)):
    if get_user_by_email(db,user.email): raise HTTPException(status_code=400,detail='Email already registered')
    return create_user(db,user)
@router.post('/login',response_model=Token)
def login_user(form_data:OAuth2PasswordRequestForm=Depends(),db:Session=Depends(get_db)):
    u=get_user_by_email(db,form_data.username)
    if not u or not verify_password(form_data.password,u.hashed_password): raise HTTPException(status_code=401,detail='Invalid email or password')
    return {'access_token':create_access_token({'sub':u.email}),'token_type':'bearer'}
def get_current_user(token:str=Depends(oauth2_scheme),db:Session=Depends(get_db))->User:
    payload=decode_access_token(token); email=payload.get('sub') if payload else None
    if not email: raise HTTPException(status_code=401,detail='Invalid or expired token')
    u=get_user_by_email(db,email)
    if not u: raise HTTPException(status_code=404,detail='User not found')
    return u
@router.get('/me',response_model=UserResponse)
def me(current_user:User=Depends(get_current_user)): return current_user
