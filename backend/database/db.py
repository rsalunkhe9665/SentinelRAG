from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# The default connection string for MySQL using PyMySQL. 
# It connects to the "sentinelrag" database on localhost.
# Update the root user password as needed.
SQLALCHEMY_DATABASE_URL = "mysql+pymysql://root:Rahul%409665@localhost/sentinelrag"

engine = create_engine(SQLALCHEMY_DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
