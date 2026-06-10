from pydantic import BaseModel
from datetime import datetime


class FeedbackBase(BaseModel):
    title: str
    message: str


class FeedbackCreate(FeedbackBase):
    pass


class FeedbackResponse(FeedbackBase):
    id: int
    status: str
    created_at: datetime

    class Config:
        from_attributes = True