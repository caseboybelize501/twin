from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

table_name = "twin_parameters"
Base = declarative_base()


class TwinParameter(Base):
    __tablename__ = table_name
    
    id = Column(Integer, primary_key=True)
    twin_id = Column(String(50), nullable=False)
    parameter_name = Column(String(100), nullable=False)
    value = Column(Float, nullable=False)
    updated_at = Column(DateTime, default=datetime.utcnow)


class ParameterStore:
    def __init__(self, db_url="postgresql://user:password@localhost/db"):
        self.engine = create_engine(db_url)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)
    
    def get_parameter(self, twin_id: str, param_name: str) -> float:
        session = self.Session()
        try:
            param = session.query(TwinParameter).filter(
                TwinParameter.twin_id == twin_id,
                TwinParameter.parameter_name == param_name
            ).first()
            return param.value if param else 0.0
        finally:
            session.close()
    
    def set_parameter(self, twin_id: str, param_name: str, value: float):
        session = self.Session()
        try:
            param = session.query(TwinParameter).filter(
                TwinParameter.twin_id == twin_id,
                TwinParameter.parameter_name == param_name
            ).first()
            
            if param:
                param.value = value
                param.updated_at = datetime.utcnow()
            else:
                new_param = TwinParameter(
                    twin_id=twin_id,
                    parameter_name=param_name,
                    value=value
                )
                session.add(new_param)
            
            session.commit()
        finally:
            session.close()