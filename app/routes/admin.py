from fastapi import APIRouter, Request, Form, Depends, HTTPException, status
from fastapi.responses import RedirectResponse
from fastapi.templating import Jinja2Templates
from fastapi.security import HTTPBasic, HTTPBasicCredentials
from sqlalchemy.orm import Session
import secrets

from app.database.session import get_db
from app.models.feedback import Feedback
from app.core.config import ADMIN_USERNAME, ADMIN_PASSWORD, FEEDBACK_STATUSES
from typing import List


router = APIRouter()

templates = Jinja2Templates(directory="app/templates")
security = HTTPBasic()


def check_admin(credentials: HTTPBasicCredentials = Depends(security)):
    username_ok = secrets.compare_digest(credentials.username, ADMIN_USERNAME)
    password_ok = secrets.compare_digest(credentials.password, ADMIN_PASSWORD)

    if not username_ok or not password_ok:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Basic"},
        )

    return credentials.username


@router.get("/admin")
def admin_dashboard(
    request: Request,
    db: Session = Depends(get_db),
    admin: str = Depends(check_admin)
):
    feedbacks = db.query(Feedback).order_by(Feedback.created_at.desc()).all()

    return templates.TemplateResponse(
        request=request,
        name="admin.html",
        context={
            "feedbacks": feedbacks,
            "statuses": FEEDBACK_STATUSES,
            "is_admin": True
        }
    )


@router.post("/admin/feedbacks/update-statuses")
def update_feedback_statuses(
    status_feedback_ids: List[int] = Form(...),
    status_values: List[str] = Form(...),
    db: Session = Depends(get_db),
    admin: str = Depends(check_admin)
):
    for feedback_id, status_value in zip(status_feedback_ids, status_values):
        if status_value not in FEEDBACK_STATUSES:
            continue

        feedback = db.query(Feedback).filter(Feedback.id == feedback_id).first()

        if feedback:
            feedback.status = status_value

    db.commit()

    return RedirectResponse(url="/admin?updated=1", status_code=303)


@router.get("/logout")
def logout():
    return RedirectResponse(url="/", status_code=303)


@router.post("/admin/feedbacks/update-statuses")
def update_feedback_statuses(
    feedback_ids: List[int] = Form(...),
    status_values: List[str] = Form(...),
    db: Session = Depends(get_db),
    admin: str = Depends(check_admin)
):
    for feedback_id, status_value in zip(feedback_ids, status_values):
        if status_value not in FEEDBACK_STATUSES:
            continue

        feedback = db.query(Feedback).filter(Feedback.id == feedback_id).first()

        if feedback:
            feedback.status = status_value

    db.commit()

    return RedirectResponse(url="/admin?updated=1", status_code=303)


@router.post("/admin/feedbacks/delete-selected")
def delete_selected_feedbacks(
    feedback_ids: List[int] = Form(...),
    db: Session = Depends(get_db),
    admin: str = Depends(check_admin)
):
    db.query(Feedback).filter(Feedback.id.in_(feedback_ids)).delete(
        synchronize_session=False
    )
    db.commit()

    return RedirectResponse(url="/admin?deleted=1", status_code=303)


@router.post("/admin/feedbacks/delete-all")
def delete_all_feedbacks(
    db: Session = Depends(get_db),
    admin: str = Depends(check_admin)
):
    db.query(Feedback).delete()
    db.commit()

    return RedirectResponse(url="/admin?deleted_all=1", status_code=303)