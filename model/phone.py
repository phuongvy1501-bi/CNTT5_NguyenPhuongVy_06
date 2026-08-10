from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class PhoneCreate(Base):
    __tablename__ = "phones"

    id = Column(Integer, primary_key=True, autoincrement=True)
    phone_code = Column(String(10), unique=True, nullable=False)
    customer_name = Column(String(100), nullable=False)
    price = Column(Float, default=0.0, nullable=False)
    brand_id = Column(Integer,ForeignKey )

    brand = relationship("BrandsCreate", back_populates="phone")