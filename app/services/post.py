from sqlalchemy.ext.asyncio import AsyncSession

from app.model.post import Post
from app.repositories.post import PostRepository
from app.schemas.post import PostCreate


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
