import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv('d:/Bank-Management-System/.env')
uri = os.getenv("DATABASE_URL")

try:
    engine = create_engine(uri)
    with engine.connect() as conn:
        res = conn.execute(text("SELECT VERSION()"))
        version = res.fetchone()[0]
        print(f"MySQL Version: {version}")
except Exception as e:
    print(f"Error: {e}")
