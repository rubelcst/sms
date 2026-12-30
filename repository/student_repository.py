from database import Sessionlocal
from model.teacher_model import Student

class StudentRepository:
    def __init__(self):
        self.session = Sessionlocal()

    def add_student(self, student: Student):
        self.session.add(student)
        self.session.flush()
        self.session.commit()
        self.session.refresh(student)
        return student

    def get_all_students(self):
        return self.session.query(Student).all()

    def delete_student(self, student_id: int):
        student = self.session.query(Student).filter(Student.id == student_id).first()
        if student:
            self.session.delete(student)
            self.session.commit()
            return True
        return False

    def update_student(self, roll: str, student_payload: dict):
        student = self.session.query(Student).filter(Student.roll_number == roll).first()
        for key, value in student_payload.items():
            setattr(student, key, value)
            self.session.commit()
            self.session.refresh(student)
        return student