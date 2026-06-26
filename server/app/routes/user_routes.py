from flask import Blueprint, request, jsonify

user_bp = Blueprint('users', __name__, url_prefix='/api/users')

@user_bp.route('/profile', methods=['GET'])
def get_profile():
    """Get current user profile"""
    # Implementation here
    return jsonify({'user': {}}), 200

@user_bp.route('/profile', methods=['PUT'])
def update_profile():
    """Update user profile"""
    data = request.get_json()
    # Implementation here
    return jsonify({'user': {}}), 200

@user_bp.route('', methods=['GET'])
def get_all_users():
    """Get all users (admin only)"""
    # Implementation here
    return jsonify({'users': []}), 200

@user_bp.route('/<int:user_id>', methods=['GET'])
def get_user(user_id):
    """Get user by ID"""
    # Implementation here
    return jsonify({'user': {}}), 200
