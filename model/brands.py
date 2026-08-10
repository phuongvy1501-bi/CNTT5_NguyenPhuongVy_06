from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from database import Base

class BrandsCreate(Base):
    __tablename__ = "brands"

    id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String(50), unique=True, nullable=False)

    phone = relationship("PhoneCreate", back_populates="brand")