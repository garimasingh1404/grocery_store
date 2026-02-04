from pydantic import BaseModel

class UserCreateDTO(BaseModel):
    customer_name: str
    mobile_number: str
    address: str
    user_details: str
