import uuid
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field, field_validator


class PostCreate(BaseModel):
    title: str = Field(..., min_length=3, max_length=200)
    content: str = Field(..., min_length=1)
    tags: list[str] = Field(default_factory=list, max_length=10)

    @field_validator("title", "content")
    @classmethod
    def must_not_be_blank(cls, v: str) -> str:
        cleaned = v.strip()
        if not cleaned:
            raise ValueError("must not be blank")
        return cleaned

    @field_validator("tags")
    @classmethod
    def clean_tags(cls, v: list[str]) -> list[str]:
        cleaned_tags = []
        for tag in v:
            if tag.strip():
                clean = tag.strip().lower()
                if clean not in cleaned_tags:
                    cleaned_tags.append(clean)
        return cleaned_tags


class PostOut(BaseModel):
    model_config = ConfigDict(
        from_attributes=True
    )  # alchemy return class object setting as configdict mentioning you are allowed call fields using .

    id: uuid.UUID
    title: str
    content: str
    tags: list[str]
    created_at: datetime
    updated_at: datetime
