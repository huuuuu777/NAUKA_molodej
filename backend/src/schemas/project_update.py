from pydantic import BaseModel, Field


class ProjectUpdateSchema(BaseModel):

    title: str = Field(
        min_length=3, 
        max_length=255
    )

    description: str = Field(
        min_length=10
    )



