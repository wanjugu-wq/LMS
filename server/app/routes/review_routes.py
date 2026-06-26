from flask import Blueprint, request, jsonify

review_bp = Blueprint('reviews', __name__, url_prefix='/api/reviews')

@review_bp.route('/tutor/<int:tutor_id>', methods=['GET'])
def get_tutor_reviews(tutor_id):
    """Get reviews for a tutor"""
    # Implementation here
    return jsonify({'reviews': []}), 200

@review_bp.route('', methods=['POST'])
def create_review():
    """Create a review"""
    data = request.get_json()
    # Implementation here
    return jsonify({'message': 'Review created'}), 201

@review_bp.route('/<int:review_id>', methods=['PUT'])
def update_review(review_id):
    """Update a review"""
    data = request.get_json()
    # Implementation here
    return jsonify({'message': 'Review updated'}), 200

@review_bp.route('/<int:review_id>', methods=['DELETE'])
def delete_review(review_id):
    """Delete a review"""
    # Implementation here
    return jsonify({'message': 'Review deleted'}), 200
