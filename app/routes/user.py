from fastapi import APIRouter, Request, Form, Depends
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.models.feedback import Feedback

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


@router.get("/")
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "is_admin": False
        }
    )


@router.post("/feedbacks")
def create_feedback(
    title: str = Form(...),
    message: str = Form(...),
    rating: int = Form(...),
    db: Session = Depends(get_db)
):
    feedback = Feedback(
        title=title,
        message=message,
        rating=rating
    )

    db.add(feedback)
    db.commit()
    db.refresh(feedback)

    return RedirectResponse(url="/?success=1", status_code=303)