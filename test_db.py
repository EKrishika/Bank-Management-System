import os
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

# Try different locations for .env
load_dotenv('d:/Bank-Management-System/.env')

uri = os.getenv("DATABASE_URL")
print(f"Testing URI: {uri}")

try:
    engine = create_engine(uri)
    with engine.connect() as conn:
        res = conn.execute(text("SELECT 1"))
        print("Connection Successful!")
except Exception as e:
    print(f"Connection Failed: {e}")
