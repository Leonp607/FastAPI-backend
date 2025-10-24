from fastapi import FastAPI, Response, status, HTTPException, Depends, APIRouter
from sqlalchemy.orm import Session
from sqlalchemy import func
from .. import models, schemas, oauth2
from ..database import get_db
from ..utils import query_post_with_votes

router = APIRouter(prefix="/posts", tags=['Posts'])
 
#GET ALL POSTS
@router.get("/", response_model=list[schemas.PostOut])
def get_posts(db: Session = Depends(get_db), current_user:int = Depends(oauth2.get_current_user), limit: int = 10):
    posts = query_post_with_votes(db)
    return posts
   
#GET A SPECIFIC POST
@router.get("/{id}", response_model=schemas.PostOut)
def get_post(
    id: int,
    db: Session = Depends(get_db),
    current_user: int = Depends(oauth2.get_current_user)
):
    post = query_post_with_votes(db, post_id=id)
    if not post:
        raise HTTPException(status_code=404, detail=f"Post with id {id} not found")
    return post
    

#CREATE A POST
@router.post("/", status_code=201, response_model=schemas.Post)
def create_posts(post: schemas.PostCreate, db: Session = Depends(get_db), current_user: int = Depends(oauth2.get_current_user)):
    new_post = models.Post(owner_id=current_user.id, **post.dict())
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


#DELETE A POST
@router.delete("/{id}", status_code=204)
def delete_post(id: int, db: Session = Depends(get_db), current_user: models.User = Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()
    if post is None:
        raise HTTPException(status_code = 404, detail=f"post with id {id} not found")
    if post.owner_id != current_user.id:
        raise HTTPException(status_code = 403, detail="Not authorized to perform requested action")
    post_query.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=204)

#UPDATE A POST
@router.put("/{id}", response_model=schemas.Post,)
def update_post(id: int, updated_post: schemas.PostCreate, db: Session = Depends(get_db), current_user:models.User = Depends(oauth2.get_current_user)):
    post_query = db.query(models.Post).filter(models.Post.id == id)
    post = post_query.first()
    if post == None:
        raise HTTPException(status_code = 404, detail=f"post with id {id} not found")
    if post.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to preform requested action")
    post_query.update(updated_post.dict(), synchronize_session=False)
    db.commit()
    db.refresh(post)
    return post_query.first()

