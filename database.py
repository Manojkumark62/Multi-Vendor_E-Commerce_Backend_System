from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

database_url = 'mysql+pymysql://root:Stackly@localhost:3306/MultiVendor_db'

engine = create_engine(database_url)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)  # Fixed: removed extra spaces

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()