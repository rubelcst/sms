from fastapi import FastAPI
from model.teacher_model import Teacher, Student, Course
from database import Base, engine
from controller.student_controller import router

app = FastAPI()
Base.metadata.create_all(engine)
app.include_router(router)
