from sqlalchemy import create_engine, Column, Integer, String, DateTime, Float, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

Base = declarative_base()

class Twin(Base):
    __tablename__ = "twins"
    
    id = Column(String(50), primary_key=True)
    name = Column(String(100))
    domain = Column(String(50))
    description = Column(Text)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Observation(Base):
    __tablename__ = "observations"
    
    id = Column(Integer, primary_key=True)
    twin_id = Column(String(50))
    timestamp = Column(DateTime)
    features = Column(Text)  # JSON string
    event_type = Column(String(100))
    created_at = Column(DateTime, default=datetime.utcnow)


class SimulationRun(Base):
    __tablename__ = "simulation_runs"
    
    id = Column(Integer, primary_key=True)
    twin_id = Column(String(50))
    job_id = Column(String(100))
    scenario = Column(Text)  # JSON string
    status = Column(String(20))
    results = Column(Text)   # JSON string
    created_at = Column(DateTime, default=datetime.utcnow)
    completed_at = Column(DateTime)


class CalibrationEvent(Base):
    __tablename__ = "calibration_events"
    
    id = Column(Integer, primary_key=True)
    twin_id = Column(String(50))
    window_hours = Column(Integer)
    accuracy_before = Column(Float)
    accuracy_after = Column(Float)
    updated_at = Column(DateTime, default=datetime.utcnow)

# Create engine and session
engine = create_engine("postgresql://user:password@localhost/db")
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)