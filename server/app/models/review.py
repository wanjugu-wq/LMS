from datetime import datetime

# SQLAlchemy model placeholder
class Review:
    """Review model"""
    def __init__(self, student_id, tutor_id, rating, comment):
        self.student_id = student_id
        self.tutor_id = tutor_id
        self.rating = rating
        self.comment = comment
        self.created_at = datetime.now()
