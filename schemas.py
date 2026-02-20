from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Wishes(BaseModel):
    creator_id: Optional[Union[int, float]]=None
    slug: Optional[str]=None
    recipient_name: Optional[str]=None
    is_published: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadWishes(BaseModel):
    creator_id: Optional[Union[int, float]]=None
    slug: Optional[str]=None
    recipient_name: Optional[str]=None
    is_published: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class WishContents(BaseModel):
    wish_id: Optional[Union[int, float]]=None
    message: Optional[str]=None
    photo_url: Optional[str]=None
    theme_id: Optional[str]=None
    music_id: Optional[str]=None


class ReadWishContents(BaseModel):
    wish_id: Optional[Union[int, float]]=None
    message: Optional[str]=None
    photo_url: Optional[str]=None
    theme_id: Optional[str]=None
    music_id: Optional[str]=None
    class Config:
        from_attributes = True




class PostWishes(BaseModel):
    creator_id: Optional[Union[int, float]]=None
    slug: Optional[str]=None
    recipient_name: Optional[str]=None
    is_published: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWishesId(BaseModel):
    id: Union[int, float] = Field(...)
    creator_id: Optional[Union[int, float]]=None
    slug: Optional[str]=None
    recipient_name: Optional[str]=None
    is_published: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWishContents(BaseModel):
    wish_id: Optional[Union[int, float]]=None
    message: Optional[str]=None
    photo_url: Optional[str]=None
    theme_id: Optional[str]=None
    music_id: Optional[str]=None

    class Config:
        from_attributes = True



class PutWishContentsId(BaseModel):
    id: Union[int, float] = Field(...)
    wish_id: Optional[Union[int, float]]=None
    message: Optional[str]=None
    photo_url: Optional[str]=None
    theme_id: Optional[str]=None
    music_id: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetWishContentsIdQueryParams(BaseModel):
    """Query parameter validation for get_wish_contents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWishesIdQueryParams(BaseModel):
    """Query parameter validation for get_wishes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWishesIdQueryParams(BaseModel):
    """Query parameter validation for delete_wishes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWishContentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_wish_contents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
