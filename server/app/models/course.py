from datetime import datetime

# SQLAlchemy model placeholder
class Course:
    """Course model"""
    def __init__(self, title, description, tutor_id, category):
        self.title = title
        self.description = description
        self.tutor_id = tutor_id
        self.category = category
        self.created_at = datetime.now()
        self.updated_at = datetime.now()
