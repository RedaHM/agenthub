from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import models

router = APIRouter()

# ✅ DB connection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ✅ Add tool
@router.post("/tools")
def add_tool(tool: dict, db: Session = Depends(get_db)):
    new_tool = models.Tool(
    	name=tool.get("name"),
    	description=tool.get("description"),
    	endpoint_url=tool.get("endpoint_url"),
    	method=tool.get("method"),
    	input_schema=tool.get("input_schema"),
    	tags=tool.get("tags"),

    	success_rate=1.0,
    	latency_ms=0,
    	usage_count=0
)


    db.add(new_tool)
    db.commit()
    db.refresh(new_tool)

    return {
        "status": "success",
        "data": new_tool
    }


# ✅ Get all tools
@router.get("/tools")
def get_tools(sort: str = "none", db: Session = Depends(get_db)):

    tools = db.query(models.Tool).all()

    # ✅ Ranking logic
    if sort == "best":
   	 tools = sorted(
        	tools,
        	key=lambda t: (
            		t.usage_count,        # ✅ most important
            		t.success_rate,       # ✅ then reliability
            		-t.latency_ms         # ✅ then speed
        	),
        	reverse=True
    	)

    return {
        "status": "success",
        "data": tools
    }
@router.get("/ai-tools-manifest")
def ai_manifest(db: Session = Depends(get_db)):
    tools = db.query(models.Tool).all()

    formatted_tools = []

    for tool in tools:
        formatted_tools.append({
            "id": tool.id,
            "name": tool.name,
            "description": tool.description,
            "endpoint": tool.endpoint_url,
            "method": tool.method,
            "input_schema": tool.input_schema,
            "tags": tool.tags
        })

    return {
        "platform": "AgentHub",
        "version": "1.0",
        "tools": formatted_tools
    }
