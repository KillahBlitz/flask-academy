from extensions import db

class Course(db.Model):
    id_course = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(100), nullable=False)
    instructor = db.Column(db.String(100), nullable=False)
    duration = db.Column(db.Numeric(5, 2), nullable=False)

    def __repr__(self):
        return f'<Course {self.title}>'