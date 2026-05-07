from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models
from app.services.executor import execute_tool

router = APIRouter()

# DB connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/execute")
def run_tool(data: dict, db: Session = Depends(get_db)):
    tool = db.query(models.Tool).filter(models.Tool.id == data.get("tool_id")).first()

    if not tool:
        return {"error": "Tool not found"}

    return execute_tool(tool, data.get("input", {}), db)
