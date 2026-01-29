from hmac import new
from os import name
from fastapi import Depends, FastAPI, Response, status, HTTPException
from sqlalchemy.orm import Session

from database import get_db
from models import ContactForm
from schema import ContactCreate

app = FastAPI(title="Contact form")

@app.get("/")
def read_root():
    """
    Handles GET requests to the root URL (/).
    Returns a simple JSON response.
    """
    return {"Hello": "World"}

@app.post("/user/contact", status_code=status.HTTP_201_CREATED)
def create_contact(contact: ContactCreate, db: Session = Depends(get_db), response =  Response()):
    try:
        new_contact= ContactForm(name=contact.name, email=contact.email, message=contact.message)
        db.add(new_contact)
        db.commit()
        db.refresh(new_contact)
        return {"success": True, "message": "Created successfully"}
    except Exception as e:
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(e)
        )
