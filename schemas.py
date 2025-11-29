from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Posts(BaseModel):
    author_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    content: Optional[str]=None
    excerpt: Optional[str]=None
    featured_image: Optional[str]=None
    status: Optional[str]=None
    published_at: Optional[Any]=None
    created_at: Optional[Any]=None


class ReadPosts(BaseModel):
    author_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    content: Optional[str]=None
    excerpt: Optional[str]=None
    featured_image: Optional[str]=None
    status: Optional[str]=None
    published_at: Optional[Any]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    post_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    is_approved: Optional[int]=None
    created_at: Optional[Any]=None


class ReadComments(BaseModel):
    post_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    is_approved: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None


class ReadCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None
    class Config:
        from_attributes = True




class PostComments(BaseModel):
    post_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    is_approved: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPosts(BaseModel):
    author_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    content: Optional[str]=None
    excerpt: Optional[str]=None
    featured_image: Optional[str]=None
    status: Optional[str]=None
    published_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPostsId(BaseModel):
    id: Optional[int]=None
    author_id: Optional[int]=None
    title: Optional[str]=None
    slug: Optional[str]=None
    content: Optional[str]=None
    excerpt: Optional[str]=None
    featured_image: Optional[str]=None
    status: Optional[str]=None
    published_at: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: Optional[int]=None
    post_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    is_approved: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    username: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    description: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePostsIdQueryParams(BaseModel):
    """Query parameter validation for delete_posts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPostsIdQueryParams(BaseModel):
    """Query parameter validation for get_posts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
