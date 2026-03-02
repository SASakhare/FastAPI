from fastapi import Response, status, HTTPException, Depends
from fastapi.params import Body
from typing import List, Optional
from .. import models
from ..database import engine, Base, SessionLocal, get_db
from sqlalchemy.orm import Session
from ..schemas import *
from fastapi import APIRouter
from . import auth2
from sqlalchemy import func

router = APIRouter(prefix="/posts", tags=["Posts"])


# * testing routes
# @app.get("/sqlalchemy")
# def test_posts(db: Session = Depends(get_db)):


#     posts=db.query(models.Posts).all()
#     # db.commit()

#     return {'data':posts}


@router.get("/", response_model=List[Post])
# @router.get("/", response_model=List[PostOut])
async def get_posts(
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth2.get_current_user),
    limit: int = 10,
    skip: int = 0,
    search: Optional[str] = "",
):
    # cursor.execute(
    #     """
    # SELECT * FROM "Posts"
    # """
    # )
    # posts = cursor.fetchall()
    # if search is "":
    #     posts = db.query(models.Posts).filter(models.Posts.owner_id ==current_user.id ).limit(limit).offset(skip).all()
    # else:
    #     posts = db.query(models.Posts).filter(models.Posts.title.contains(search)).filter(models.Posts.owner_id ==current_user.id ).limit(limit).offset(skip).all()
    posts = (
        db.query(models.Posts)
        .filter(models.Posts.title.contains(search))
        .limit(limit)
        .offset(skip)
        .all()
    )

    # results = (
    #     db.query(models.Posts, func.count(models.Vote.post_id).label("votes"))
    #     .join(models.Vote, models.Vote.post_id == models.Posts.id, isouter=True)
    #     .filter(models.Posts.title.contains(search))
    #     .group_by(models.Posts.id)
    #     .limit(limit)
    #     .offset(skip)
    #     .all()
    # )3
    # for post, votes in results:
    #     print({"post":post.title, "votes": votes})
        
    # return [{"post": post, "votes": votes} for post, votes in results]
    return posts


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=Post)
async def create_post(
    post: PostCreate = Body(...),
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth2.get_current_user),
):

    # cursor.execute(
    #     """
    #     INSERT INTO "Posts" (title ,content ,published) VALUES (%s , %s , %s)
    #     RETURNING *
    #     """,
    #     (post.title, post.content, post.published),
    # )

    # new_post = cursor.fetchone()
    # conn.commit()

    new_post = models.Posts(**post.model_dump())
    new_post.owner_id = current_user.id
    db.add(new_post)
    db.commit()
    db.refresh(new_post)
    return new_post


#! id => is the path parameter . id is string
@router.get("/{id}", response_model=Post)
def get_post(
    id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth2.get_current_user),
):
    # print(id)

    # cursor.execute(
    #     """
    #     SELECT * FROM "Posts" WHERE id= %s
    #     """,
    #     (id,),
    # )

    # post = cursor.fetchone()
    # # post = find_post(id)

    post = db.query(models.Posts).filter(models.Posts.id == id).first()

    if not post:
        # response.status_code = status.HTTP_404_NOT_FOUND
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id :{id} not found.",
        )

    if post.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorize to perform requested action .",
        )

    return post


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(
    id: int,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth2.get_current_user),
):
    # * deleting post

    # cursor.execute(
    #     """
    #     DELETE FROM "Posts" WHERE id = %s RETURNING *
    #     """,
    #     (str(id),),
    # )

    # delete_post = cursor.fetchone()

    # conn.commit()

    delete_post = db.query(models.Posts).filter(models.Posts.id == id)

    if delete_post.first() is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id :{id} does not exist",
        )

    if delete_post.first().owner_id != current_user.id:

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorize to perform requested action .",
        )

    delete_post.delete(synchronize_session=False)

    db.commit()

    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.put("/{id}", response_model=Post)
def update_post(
    id: int,
    post: PostCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(auth2.get_current_user),
):

    # print(post)
    # # post_dict=post.model_dump()
    # post_dict['id']=id
    # # my_posts[ind]=post_dict
    # my_posts.append(post_dict)

    # cursor.execute(
    #     """
    #     UPDATE "Posts" SET title = %s , content = %s ,published = %s WHERE id=%s
    #     RETURNING *
    #     """,
    #     (post.title, post.content, post.published, id),
    # )

    # update_post = cursor.fetchone()
    # conn.commit()

    update_post_query = db.query(models.Posts).filter(models.Posts.id == id)
    update_post = update_post_query.first()
    if update_post is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with id :{id} does not exist",
        )

    if update_post.owner_id != current_user.id:

        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not authorize to perform requested action .",
        )

    update_post_query.update(post.model_dump(), synchronize_session=False)
    db.commit()
    db.refresh(update_post)

    return update_post
