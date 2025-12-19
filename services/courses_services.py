from extensions import db
from models import Course


def get_all_courses():
    return Course.query.all()

def add_course(name, instructor, duration):
    new_course = Course(name=name, instructor=instructor, duration=duration)
    db.session.add(new_course)
    db.session.commit()
    return new_course

def get_course_by_id(course_id):
    return Course.query.get(course_id)

def edit_course(course_id, name, instructor, duration):
    course = Course.query.get(course_id)
    if course:
        course.name = name
        course.instructor = instructor
        course.duration = duration
        db.session.commit()
    return course

def delete_course(course_id):
    course = Course.query.get(course_id)
    if course:
        db.session.delete(course)
        db.session.commit()
        return True
    return False