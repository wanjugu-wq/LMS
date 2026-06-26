from datetime import datetime

# SQLAlchemy model placeholder
class Enrollment:
    """Enrollment model"""
    def __init__(self, student_id, course_id):
        self.student_id = student_id
        self.course_id = course_id
        self.enrolled_at = datetime.now()
        self.progress = 0
