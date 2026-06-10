from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.database.session import Base, engine
from app.routes import user, admin

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Board Feedback System")

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(user.router)
app.include_router(admin.router)