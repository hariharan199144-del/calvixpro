from sqlalchemy.orm import Session
from app.core.security import hash_password
from app.models.user import User
from app.schemas.user import UserCreate

def get_user_by_email(db:Session,email:str): return db.query(User).filter(User.email==email).first()
def create_user(db:Session,user:UserCreate):
    obj=User(full_name=user.full_name,email=user.email,hashed_password=hash_password(user.password))
    db.add(obj); db.commit(); db.refresh(obj); return obj
