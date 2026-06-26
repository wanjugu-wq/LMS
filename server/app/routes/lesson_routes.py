from flask import Blueprint, request, jsonify

lesson_bp = Blueprint('lessons', __name__, url_prefix='/api/lessons')

@lesson_bp.route('', methods=['GET'])
def get_lessons():
    """Get all lessons"""
    # Implementation here
    return jsonify({'lessons': []}), 200

@lesson_bp.route('/<int:lesson_id>', methods=['GET'])
def get_lesson(lesson_id):
    """Get lesson by ID"""
    # Implementation here
    return jsonify({'lesson': {}}), 200

@lesson_bp.route('', methods=['POST'])
def create_lesson():
    """Create a new lesson"""
    data = request.get_json()
    # Implementation here
    return jsonify({'message': 'Lesson created'}), 201
