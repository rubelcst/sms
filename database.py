from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://student_21q6_user:CnXPmyXJ5uQnJTbSUnXgHlplz4o6x1AT@dpg-dcqbukg8v5cc738nccdg-a.oregon-postgres.render.com/student_21q6"
engine = create_engine(DATABASE_URL)
Sessionlocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()