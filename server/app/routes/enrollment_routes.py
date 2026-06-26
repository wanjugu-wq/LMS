from flask import Blueprint, request, jsonify

enrollment_bp = Blueprint('enrollments', __name__, url_prefix='/api/enrollments')

@enrollment_bp.route('', methods=['GET'])
def get_enrollments():
    """Get user enrollments"""
    # Implementation here
    return jsonify({'enrollments': []}), 200

@enrollment_bp.route('', methods=['POST'])
def create_enrollment():
    """Enroll in a course"""
    data = request.get_json()
    # Implementation here
    return jsonify({'message': 'Enrollment successful'}), 201
