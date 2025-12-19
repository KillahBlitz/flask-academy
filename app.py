import os
from flask import Flask, render_template, redirect, url_for
from dotenv import load_dotenv
from extensions import db, migrate
from models import Course
from services import courses_services
from forms import CourseForm

def create_app():
    app = Flask(__name__)

    app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'default_secret_key')

    user = os.getenv('DB_USER')
    password = os.getenv('DB_PASSWORD')
    host = os.getenv('DB_HOST', 'localhost')
    port = os.getenv('DB_PORT')
    data_base = os.getenv('DB_NAME')

    app.config['SQLALCHEMY_DATABASE_URI'] = f'mysql+pymysql://{user}:{password}@{host}:{port}/{data_base}'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    migrate.init_app(app, db)

    @app.route('/')
    def index():
        courses = courses_services.get_all_courses()
        return render_template('index.html', courses=courses)

    @app.route('/add-course', methods=["GET", "POST"])
    def add_course():
        form = CourseForm()
        if form.validate_on_submit():
            name = form.name.data
            instructor = form.instructor.data
            duration = form.duration.data
            courses_services.add_course(name, instructor, duration)
            return redirect(url_for('index'))
        return render_template('add_course.html', form=form)
    
    @app.route('/edit-course/<int:course_id>', methods=["GET", "POST"])
    def edit_course(course_id):
        course = courses_services.get_course_by_id(course_id)
        if not course:
            return redirect(url_for('index'))
        
        form = CourseForm()
        if form.validate_on_submit():
            name = form.name.data
            instructor = form.instructor.data
            duration = form.duration.data
            courses_services.edit_course(course_id, name, instructor, duration)
            return redirect(url_for('index'))
        
        return render_template('edit_course.html', course=course, form=form)
    
    @app.route('/delete-course/<int:course_id>', methods=["POST"])
    def delete_course(course_id):
        courses_services.delete_course(course_id)
        return redirect(url_for('index'))

    return app

if __name__ == '__main__':
    load_dotenv()
    app = create_app()
    app.run(debug=True)