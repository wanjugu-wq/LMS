from datetime import datetime

# SQLAlchemy model placeholder
class Note:
    """Note model"""
    def __init__(self, student_id, lesson_id, content):
        self.student_id = student_id
        self.lesson_id = lesson_id
        self.content = content
        self.created_at = datetime.now()
        self.updated_at = datetime.now()
