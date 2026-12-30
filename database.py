from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://student_cd60_user:ts9FX3uWcWeIt0uZiQMaATVUc0GKd3sT@dpg-dcq9mfnlot8c73fkinv0-a.oregon-postgres.render.com/student_cd60"
engine = create_engine(DATABASE_URL)
Sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()