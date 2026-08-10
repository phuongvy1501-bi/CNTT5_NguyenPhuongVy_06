from pydantic import BaseModel, ConfigDict, Field

class PhoneCreate(BaseModel):
    phone_code: str = Field(..., min_length=4, max_length=10)
    price: int = Field(..., gt =0)
    brand_id: int   

class PhoneResponse(BaseModel):
    id: int
    phone_code: str
    price: float    
    brand_id: int
    model_config = ConfigDict(from_attributes=True) 