from datetime import datetime

# SQLAlchemy model placeholder
class TutorApplication:
    """Tutor Application model"""
    def __init__(self, user_id, qualifications, experience, bio):
        self.user_id = user_id
        self.qualifications = qualifications
        self.experience = experience
        self.bio = bio
        self.status = 'pending'  # pending, approved, rejected
        self.created_at = datetime.now()
