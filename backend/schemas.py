
from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)


class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr

    model_config = {"from_attributes": True}


class UserLogin(BaseModel):
    email: EmailStr
    password: str = Field(min_length=1, max_length=128)


class ProjectCreate(BaseModel):
    name: str = Field(min_length=2, max_length=150)


class ProjectResponse(BaseModel):
    id: int
    name: str
    user_id: int

    model_config = {"from_attributes": True}


class RepositoryCreate(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    github_url: str = Field(min_length=1, max_length=500)


class RepositoryResponse(BaseModel):
    id: int
    name: str
    github_url: str
    project_id: int

    model_config = {"from_attributes": True}

