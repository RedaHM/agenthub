from fastapi import FastAPI
from app.tools import router as tools_router
from app.execute import router as execute_router
from app.database import engine, Base
import app.models

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(tools_router)
app.include_router(execute_router)

@app.get("/")
def root():
    return {"message": "AgentHub is running 🚀"}
