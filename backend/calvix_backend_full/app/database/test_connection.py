from sqlalchemy import text
from app.database.database import engine
try:
    with engine.connect() as c: print('✅ PostgreSQL connected successfully:', c.execute(text('SELECT 1')).scalar())
except Exception as e:
    print('❌ PostgreSQL connection failed:'); print(e)
