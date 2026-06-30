from flask import Blueprint, request, jsonify
from .models import db, Course, Student, Enrollment

courses_bp = Blueprint('courses', __name__, url_prefix='/api/courses')


def make_response_json(data, status_code=200):
    return jsonify({'status': 'success', 'data': data}), status_code


@courses_bp.route('/', methods=['GET'])
def list_courses():
    courses = db.session.execute(db.select(Course)).scalars()
    return make_response_json([c.to_dict() for c in courses])


@courses_bp.route('/', methods=['POST'])
def create_course():
    payload = request.get_json()
    if not payload:
        return jsonify({'status': 'error', 'message': 'JSON body required'}), 400

    required = ['name', 'code', 'credits', 'department_id']
    missing = [f for f in required if f not in payload]
    if missing:
        return jsonify({'status': 'error', 'message': f'Missing fields: {missing}'}), 400

    course = Course(
        name=payload['name'],
        code=payload['code'],
        credits=payload['credits'],
        department_id=payload['department_id'],
    )
    db.session.add(course)
    db.session.commit()
    return make_response_json(course.to_dict(), 201)


@courses_bp.route('/<int:course_id>/', methods=['GET'])
def get_course(course_id):
    course = db.get_or_404(Course, course_id)
    return make_response_json(course.to_dict())


@courses_bp.route('/<int:course_id>/', methods=['PUT'])
def update_course(course_id):
    course = db.get_or_404(Course, course_id)
    payload = request.get_json() or {}
    for field in ['name', 'code', 'credits', 'department_id']:
        if field in payload:
            setattr(course, field, payload[field])
    db.session.commit()
    return make_response_json(course.to_dict())


@courses_bp.route('/<int:course_id>/', methods=['DELETE'])
def delete_course(course_id):
    course = db.get_or_404(Course, course_id)
    db.session.delete(course)
    db.session.commit()
    return '', 204


# Task 2 step 56: JOIN query - students enrolled in a given course
@courses_bp.route('/<int:course_id>/students/', methods=['GET'])
def get_course_students(course_id):
    students = (
        db.session.query(Student)
        .join(Enrollment, Enrollment.student_id == Student.id)
        .filter(Enrollment.course_id == course_id)
        .all()
    )
    return make_response_json([s.to_dict() for s in students])
