import os
import sqlalchemy
from sqlalchemy import create_engine, text
from dotenv import load_dotenv

load_dotenv('d:/Bank-Management-System/.env')
uri = os.getenv("DATABASE_URL")

sql_file = r'd:\Bank-Management-System\Bank-Management-System\database\schema.sql'

def run_sql():
    engine = create_engine(uri)
    with engine.connect() as conn:
        with open(sql_file, 'r') as f:
            # MySQL can't handle multiple statements in one execute() unless using specialized drivers/args
            # We'll split by semicolon for basic commands, but triggers are tricky.
            content = f.read()
            # Simple split by ';' (won't work for triggers with DELIMITER)
            # For now, let's just try to exec the whole thing if the driver supports it,
            # or split into blocks.
            
            # SQLAlchemy with pymysql usually doesn't like multiple statements.
            # Let's try to execute blocks separated by '--' or just the whole thing if it's mostly table creates.
            
            commands = content.split(';')
            for cmd in commands:
                cmd = cmd.strip()
                if not cmd or cmd.startswith('--'):
                    continue
                try:
                    conn.execute(text(cmd))
                    print(f"Executed: {cmd[:50]}...")
                except Exception as e:
                    print(f"Error in command: {cmd[:50]}...\n{e}")
        conn.commit()

if __name__ == "__main__":
    run_sql()
