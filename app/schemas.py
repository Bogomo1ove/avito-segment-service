from pydantic import BaseModel, ConfigDict, Field, field_validator


class SegmentCreate(BaseModel):
    slug: str = Field(
        min_length=1,
        max_length=100
    )

    @field_validator("slug")
    @classmethod
    def validate_slug(cls, value: str):
        value = value.strip()

        if not value:
            raise ValueError(
                "Slug не может быть пустым"
            )

        return value


class SegmentRead(BaseModel):
    id: int
    slug: str

    model_config = ConfigDict(from_attributes=True)


class UserSegmentsUpdate(BaseModel):
    add_segments: list[str] = []
    remove_segments: list[str] = []


class MessageResponse(BaseModel):
    message: str


class UserSegmentsResponse(BaseModel):
    user_id: int
    segments: list[str]