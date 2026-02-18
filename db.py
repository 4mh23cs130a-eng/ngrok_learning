import os
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

# SQLAlchemy requires 'postgresql://' instead of 'postgres://'
if DATABASE_URL:
    if DATABASE_URL.startswith("postgres://"):
        DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)
    
    # Remove invalid parameters for psycopg2 (e.g., supa=base-pooler.x)
    if "?" in DATABASE_URL:
        base_url, query_params = DATABASE_URL.split("?", 1)
        params = query_params.split("&")
        # Filter out 'supa' or other non-standard params if necessary, 
        # but usually stripping everything after 'supa' or just cleaning it works.
        clean_params = [p for p in params if not p.startswith("supa=")]
        if clean_params:
            DATABASE_URL = base_url + "?" + "&".join(clean_params)
        else:
            DATABASE_URL = base_url

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()
