from pydantic import BaseModel
from typing import Optional

class CategoryCreate(BaseModel):
    name: str

class CategoryResponse(CategoryCreate):
    id: int

    class Config:
        from_attributes = True

class NewsCreate(BaseModel):
    title: str
    image: Optional[str] = None
    video: Optional[str] = None

class NestedCategoryForNews(BaseModel):
    title: str

class NewsResponse(NewsCreate):
    id: int
    category: NestedCategoryForNews

    class Config:
        from_attributes = True


class NewsPartialUpdate(BaseModel):
    title: Optional[str] = None
    image: Optional[str] = None
    video: Optional[str] = None

class CategoryPartialUpdate(BaseModel):
    name: Optional[str] = None

class CategoryDeleteResponse(BaseModel):
    message: str

class NewsDeleteResponse(BaseModel):
    message: str
