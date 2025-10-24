from fastapi import APIRouter, Depends, HTTPException, status, Response
from sqlalchemy.orm import Session
from .. import schemas, models, utils, oauth2
from ..database import get_db
from fastapi.security.oauth2 import OAuth2PasswordRequestForm


router = APIRouter(
    tags=['Authentication']

)

@router.post("/login", response_model=schemas.Token)
def login(user_ceredentials: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    
    user = db.query(models.User).filter(models.User.email == user_ceredentials.username).first()
    if not user:
        raise HTTPException(status_code=404, detail="Invalid Ceredentials")
    if not utils.verify(user_ceredentials.password, user.password):
        raise HTTPException(status_code=404, detail="Invalid Ceredentials")
    # Create a token and return it 

    access_token = oauth2.create_access_token(data={"user_id": user.id})
    return {"access_token": access_token, "token_type": "bearer"}
