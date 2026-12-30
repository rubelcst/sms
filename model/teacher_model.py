from sqlalchemy import Column, Integer, String
from database import Base

class Teacher(Base):
    __tablename__ = 'teacher'
    id = Column(Integer, primary_key = True, autoincrement = True)
    name = Column(String(100), nullable = False)
    age = Column(Integer, nullable = False)
    email = Column(String(100), nullable = False)

class Student(Base):
    __tablename__ = 'student'
    id = Column(Integer, primary_key = True, autoincrement = True)
    name = Column(String(100), nullable = False)
    age = Column(Integer, nullable = False)
    email = Column(String(100), nullable = False)
    roll_number = Column(String(100), nullable = False, unique = True)

class Course(Base):
    __tablename__ = 'course'
    course_id = Column(Integer, primary_key = True, autoincrement = True)
    teacher = Column(String(100), nullable = False)
    student = Column(String(100), nullable = False)
    course_name = Column(String(100), nullable = False)
    course_description = Column(String(100), nullable = False)
