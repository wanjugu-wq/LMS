from datetime import datetime

# SQLAlchemy model placeholder
class Lesson:
    """Lesson model"""
    def __init__(self, title, content, course_id, order):
        self.title = title
        self.content = content
        self.course_id = course_id
        self.order = order
        self.created_at = datetime.now()
        self.updated_at = datetime.now()
