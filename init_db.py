from db import engine, Base
import models

def init_db():
    Base.metadata.create_all(bind=engine)
    print("Database initialized successfully on PostgreSQL!")

if __name__ == "__main__":
    init_db()
