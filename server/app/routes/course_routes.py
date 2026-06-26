from flask import Blueprint, request, jsonify

course_bp = Blueprint('courses', __name__, url_prefix='/api/courses')

@course_bp.route('', methods=['GET'])
def get_courses():
    """Get all courses"""
    # Implementation here
    return jsonify({'courses': []}), 200

@course_bp.route('/<int:course_id>', methods=['GET'])
def get_course(course_id):
    """Get course by ID"""
    # Implementation here
    return jsonify({'course': {}}), 200

@course_bp.route('', methods=['POST'])
def create_course():
    """Create a new course"""
    data = request.get_json()
    # Implementation here
    return jsonify({'message': 'Course created'}), 201
