
from typing import Text
from pydantic import BaseModel, EmailStr

class ContactCreate(BaseModel):
    name:str
    email:EmailStr
    message: Text