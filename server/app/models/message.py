from datetime import datetime

# SQLAlchemy model placeholder
class Message:
    """Message model"""
    def __init__(self, sender_id, receiver_id, content, conversation_id):
        self.sender_id = sender_id
        self.receiver_id = receiver_id
        self.content = content
        self.conversation_id = conversation_id
        self.created_at = datetime.now()
        self.is_read = False
