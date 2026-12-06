import uuid
from datetime import datetime
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field
from pydantic.functional_validators import AfterValidator


def clean_non_blank_str(v: str) -> str:
    cleaned = v.strip()
    if not cleaned:
        raise ValueError("must not be blank")
    return cleaned


def clean_tag_list(v: list[str]) -> list[str]:
    cleaned_tags: list[str] = []
    for tag in v:
        if tag.strip():
            clean = tag.strip().lower()
            if clean not in cleaned_tags:
                cleaned_tags.append(clean)
    return cleaned_tags


NonBlankTitle = Annotated[
    str,
    Field(min_length=3, max_length=200),
    AfterValidator(clean_non_blank_str),
]
NonBlankContent = Annotated[
    str,
    Field(min_length=1),
    AfterValidator(clean_non_blank_str),
]
CleanTags = Annotated[
    list[str],
    Field(max_length=10),
    AfterValidator(clean_tag_list),
]


class PostCreate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: NonBlankTitle
    content: NonBlankContent
    tags: CleanTags = Field(default_factory=list[str])


class PostUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")

    title: NonBlankTitle | None = None
    content: NonBlankContent | None = None
    tags: CleanTags | None = None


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
