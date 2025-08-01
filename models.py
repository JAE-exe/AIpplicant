
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import Column, Integer, String, JSON
from pydantic import BaseModel
from typing import List, Optional
Base = declarative_base()

class AnnotatedJobDB(Base):
    __tablename__ = "jobs"
    id = Column(Integer, primary_key=True, index=True)
    title = Column(String)
    company = Column(String)
    location = Column(String)
    description = Column(String)
    tech_stack = Column(JSON)
    yoe_required = Column(String)
    visa_sponsorship = Column(String)
    security_clearance = Column(String)
    education = Column(String)
    summary = Column(String)

class AnnotatedJob(BaseModel):
    title: str
    company: str
    location: str
    description: str
    tech_stack: List[str]
    yoe_required: Optional[str] = ""
    visa_sponsorship: Optional[str] = ""
    security_clearance: Optional[str] = ""
    education: Optional[str] = ""
    summary: Optional[str] = ""

    class Config:
        from_attributes = True
