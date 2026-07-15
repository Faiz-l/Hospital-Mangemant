from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# MySQL Database Connection URL
DATABASE_URL = "mysql+pymysql://root:password@localhost:3306/hospital_db"

# Engine setup: pool_pre_ping har request se pehle connection check karta hai
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,
    pool_size=10,
    max_overflow=20
)

# Har request ke liye session banane wali factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class jise inherit karke database tables (models) banenge
Base = declarative_base()

def get_db():
    """
    Dependency function jo API request aane par DB session kholega
    aur kaam khatam hote hi session ko safe tareeqe se close kar dega.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()