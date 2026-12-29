import json

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Post
from app.moderation import moderate
from app.schemas import PostCreate, PostOut, Status

router = APIRouter(prefix="/posts", tags=["posts"])
NOT_FOUND = {404: {"description": "Post not found"}}
CONFLICT = {**NOT_FOUND, 409: {"description": "Not allowed in the current status"}}


def to_out(post: Post) -> PostOut:
    return PostOut(
        id=post.id,
        title=post.title,
        content=post.content,
        status=post.status,
        flagged_reasons=json.loads(post.flagged_reasons or "[]"),
        created_at=post.created_at,
    )


def find_post(post_id: int, db: Session) -> Post:
    post = db.get(Post, post_id)
    if post is None:
        raise HTTPException(404, "Post not found")
    return post


def require_status(post: Post, needed: str, action: str):
    if post.status != needed:
        raise HTTPException(409, f"Cannot {action} a post that is {post.status}")


@router.post("/", response_model=PostOut, status_code=201, operation_id="create_post")
def create_post(data: PostCreate, db: Session = Depends(get_db)):
    post = Post(title=data.title, content=data.content)
    db.add(post)
    db.commit()
    return to_out(post)


@router.get("/", response_model=list[PostOut], operation_id="list_posts")
def list_posts(status: Status | None = None, db: Session = Depends(get_db)):
    query = db.query(Post)
    if status:
        query = query.filter(Post.status == status)
    return [to_out(p) for p in query.order_by(Post.id.desc())]


@router.get("/{post_id}", response_model=PostOut, responses=NOT_FOUND, operation_id="get_post")
def get_post(post_id: int, db: Session = Depends(get_db)):
    return to_out(find_post(post_id, db))


@router.post("/{post_id}/submit/", response_model=PostOut, responses=CONFLICT, operation_id="submit_post")
def submit_post(post_id: int, db: Session = Depends(get_db)):
    post = find_post(post_id, db)
    require_status(post, "draft", "submit")
    reasons = moderate(post.title, post.content)
    post.status = "flagged" if reasons else "approved"
    post.flagged_reasons = json.dumps(reasons) if reasons else None
    db.commit()
    return to_out(post)


@router.patch("/{post_id}/publish/", response_model=PostOut, responses=CONFLICT, operation_id="publish_post")
def publish_post(post_id: int, db: Session = Depends(get_db)):
    post = find_post(post_id, db)
    require_status(post, "approved", "publish")
    post.status = "published"
    db.commit()
    return to_out(post)
