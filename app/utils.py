from passlib.context import CryptContext
from sqlalchemy import func
from app import models

pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")

def hash(password: str):
    return pwd_context.hash(password)

def verify(plain_password, hashed_password):
    return pwd_context.verify(plain_password,hashed_password)


def query_post_with_votes(db, post_id: int = None):
    query = (
        db.query(
            models.Post,
            func.count(models.Vote.post_id).label("votes")
        )
        .join(models.Vote, models.Vote.post_id == models.Post.id, isouter=True)
        .group_by(models.Post.id)
    )

    
    if post_id is not None:
        return query.filter(models.Post.id == post_id).first()

    return query.all()
