from pydantic import BaseModel, Field, field_validator


class Post(BaseModel):
    id: int = Field(..., gt=0)
    userId: int = Field(..., gt=0)
    title: str
    body: str

    @field_validator("title", "body")
    @classmethod
    def not_empty(cls, v: str) -> str:
        if not v.strip():
            raise ValueError("must not be empty")
        return v


class CleanPost(BaseModel):
    id: int
    user_id: int
    title: str
    body: str
    title_length: int