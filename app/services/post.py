from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession

from app.model.post import Post
from app.repositories.post import PostRepository
from app.schemas.post import PostCreate, PostUpdate


class postService:
    def __init__(self, repo: PostRepository, db: AsyncSession) -> None:
        self.repo = repo
        self.db = db

    async def create_post(self, payload: PostCreate) -> Post:
        post = Post(**payload.model_dump())

        created = await self.repo.create(post)
        await self.db.commit()
        await self.db.refresh(created)
        return created

    async def get_posts(self) -> list[Post]:
        return await self.repo.get_blogs()

    async def get_single_blog(self, post_id: UUID) -> Post | None:
        return await self.repo.get_blog_withID(post_id)

    async def update_post(self, post_id: UUID, payload: PostUpdate) -> Post | None:
        updateBlog = await self.repo.get_blog_withID(post_id)
        if not updateBlog:
            return None
        for field, value in payload.model_dump(exclude_unset=True).items():
            setattr(updateBlog, field, value)
        await self.db.commit()
        await self.db.refresh(updateBlog)
        return updateBlog

    async def delete_blog(self, post_id: UUID):
        deleteBlog = await self.repo.get_blog_withID(post_id)
        if not deleteBlog:
            return None
        await self.db.delete(deleteBlog)
        await self.db.commit()
        return True
