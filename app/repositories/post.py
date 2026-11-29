from sqlalchemy.dialects.postgresql.base import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.model.post import Post


class PostRepository:
    def __init__(self, db: AsyncSession) -> None:
        self.db = db

    async def create(self, post: Post) -> Post:
        self.db.add(post)
        await self.db.flush()
        return post

    async def get_blogs(self) -> list[Post]:
        result = await self.db.scalars(select(Post))
        return list(result.all())
