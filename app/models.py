from sqlalchemy import Column, String, JSON, Float, Integer
from app.database import Base
import uuid

class Tool(Base):
    __tablename__ = "tools"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    name = Column(String, nullable=False)
    description = Column(String, nullable=True)
    endpoint_url = Column(String, nullable=False)
    method = Column(String, nullable=False)
    input_schema = Column(JSON, nullable=True)
    tags = Column(JSON, nullable=True)

    # ✅ NEW FIELDS
    success_rate = Column(Float, default=1.0)
    latency_ms = Column(Integer, default=0)
    usage_count = Column(Integer, default=0)
