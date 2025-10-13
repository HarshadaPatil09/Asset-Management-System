from fastapi import FastAPI
from src.database.database import Base, engine, get_db
from src.routers.auth import router as auth_router
from sqlalchemy.orm import Session
from src.auth.seed import run_seeds
from src.routers.workspaceowner import router as workspace_router
from src.routers.asset import router as asset_router
from src.routers.tickets import router as ticket_router
from src.routers.users import router as user_router

app = FastAPI(title="Asset Management System")

Base.metadata.create_all(bind=engine)

@app.get("/")
def root():
    return {"Welcome to Asset Management System"}

@app.on_event("startup")
def startup_event():
    db: Session = next(get_db())
    run_seeds(db)

app.include_router(auth_router)
app.include_router(user_router)
app.include_router(workspace_router)
app.include_router(asset_router)
app.include_router(ticket_router)