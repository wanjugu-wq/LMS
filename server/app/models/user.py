from datetime import datetime

# SQLAlchemy model placeholder
class User:
    """User model"""
    def __init__(self, username, email, password, role='student'):
        self.username = username
        self.email = email
        self.password = password
        self.role = role  # 'student', 'tutor', 'admin'
        self.created_at = datetime.now()
        self.updated_at = datetime.now()
