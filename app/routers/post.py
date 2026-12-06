from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.repositories.post import PostRepository
from app.schemas.post import PostCreate, PostOut, PostUpdate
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


@router.get("/{post_id}", response_model=PostOut, status_code=status.HTTP_200_OK)
async def get_single_blog(
    post_id: UUID, service: postService = Depends(get_post_service)
):
    post = await service.get_single_blog(post_id)
    if not post:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found",
        )
    return post


@router.put("/{post_id}", response_model=PostOut, status_code=status.HTTP_200_OK)
async def update_blog(
    payload: PostUpdate,
    post_id: UUID,
    service: postService = Depends(get_post_service),
):
    updatePost = await service.update_post(post_id, payload)

    if not updatePost:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Post not found"
        )
    return updatePost


@router.delete("/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_post(
    post_id: UUID,
    service: postService = Depends(get_post_service),
):
    deleted = await service.delete_blog(post_id)
    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Post not found",
        )
    return Response(status_code=status.HTTP_204_NO_CONTENT)
