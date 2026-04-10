from pydantic import BaseModel, PositiveInt, Field


class graph_schema(BaseModel):
      topic : str = Field(description="The topic of the graph")
      post : str = Field(description="The linkedIn post content")
      curated_post: str = Field(description="The curated linkedIn post content")

