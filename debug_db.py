import os
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus

# Load env vars
load_dotenv()

# Get config
host = os.getenv("DB_HOST", "localhost")
port = os.getenv("DB_PORT", "3306")
user = os.getenv("DB_USER", "root")
password = os.getenv("DB_PASSWORD", "rootroot")
database = os.getenv("DB_NAME", "sandwich_maker_api")

print(f"Loaded Configuration:")
print(f"Host: {host}")
print(f"Port: {port}")
print(f"User: {user}")
print(f"Database: {database}")
print(f"Password: {'*' * len(password) if password else 'None'}")

# Test Connection
print("\nTesting Connection...")
try:
    url = f"mysql+pymysql://{user}:{quote_plus(password)}@{host}:{port}/{database}?charset=utf8mb4"
    engine = create_engine(url)
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("Connection Successful! ✅")
except Exception as e:
    print(f"Connection Failed! ❌")
    print(f"Error: {e}")
