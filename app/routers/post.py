from fastapi import APIRouter, Depends, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.repositories.post import PostRepository
from app.schemas.post import PostCreate, PostOut
from app.services.post import postService

router = APIRouter(prefix="/posts", tags=["posts"])


# keep connection ready before endpoint call happens
def get_post_service(db: AsyncSession = Depends(get_db)) -> postService:
    return postService(repo=PostRepository(db), db=db)


@router.post("", response_model=PostOut, status_code=status.HTTP_201_CREATED)
def create_post(
    payload: PostCreate,
    service: postService = Depends(get_post_service),
) -> PostOut:
    post = service.create_post(payload)
    return PostOut.model_validate(post)


@router.get("", response_model=list[PostOut], status_code=status.HTTP_200_OK)
async def get_post(service: postService = Depends(get_post_service)):
    return await service.get_posts()
