from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime

from app.database.session import Base


class Feedback(Base):
    __tablename__ = "feedbacks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(150), nullable=False)
    message = Column(Text, nullable=False)
    rating = Column(Integer, nullable=False, default=0)
    status = Column(String(50), default="ثبت شده")
    created_at = Column(DateTime, default=datetime.utcnow)