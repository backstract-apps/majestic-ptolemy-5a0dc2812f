from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Bookmarks(BaseModel):
    user_id: int
    idea_id: int
    collection_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadBookmarks(BaseModel):
    user_id: int
    idea_id: int
    collection_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    name: str
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCategories(BaseModel):
    name: str
    description: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    idea_id: int
    author_id: int
    parent_comment_id: Optional[Union[int, float]]=None
    body: str
    created_at_dt: Optional[Any]=None


class ReadComments(BaseModel):
    idea_id: int
    author_id: int
    parent_comment_id: Optional[Union[int, float]]=None
    body: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class IdeaTags(BaseModel):
    idea_id: int
    tag_id: int
    created_at_dt: Optional[Any]=None


class ReadIdeaTags(BaseModel):
    idea_id: int
    tag_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Ideas(BaseModel):
    author_id: int
    title: str
    problem_statement: Optional[str]=None
    proposed_solution: Optional[str]=None
    target_market: Optional[str]=None
    stage: str
    category_id: Optional[Union[int, float]]=None
    upvote_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadIdeas(BaseModel):
    author_id: int
    title: str
    problem_statement: Optional[str]=None
    proposed_solution: Optional[str]=None
    target_market: Optional[str]=None
    stage: str
    category_id: Optional[Union[int, float]]=None
    upvote_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Notifications(BaseModel):
    user_id: int
    type: str
    reference_id: int
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadNotifications(BaseModel):
    user_id: int
    type: str
    reference_id: int
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    bio: Optional[str]=None
    skills: Optional[str]=None
    avatar_url: Optional[str]=None
    social_links: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProfiles(BaseModel):
    user_id: int
    bio: Optional[str]=None
    skills: Optional[str]=None
    avatar_url: Optional[str]=None
    social_links: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    name: str
    created_at_dt: Optional[Any]=None


class ReadTags(BaseModel):
    name: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Upvotes(BaseModel):
    idea_id: int
    user_id: int
    created_at_dt: Optional[Any]=None


class ReadUpvotes(BaseModel):
    idea_id: int
    user_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUpvotes(BaseModel):
    idea_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUpvotesId(BaseModel):
    id: str = Field(..., max_length=100)
    idea_id: Union[int, float] = Field(...)
    user_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: str = Field(..., max_length=100)
    description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostComments(BaseModel):
    idea_id: Union[int, float] = Field(...)
    author_id: Union[int, float] = Field(...)
    parent_comment_id: Optional[Union[int, float]]=None
    body: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: str = Field(..., max_length=100)
    idea_id: Union[int, float] = Field(...)
    author_id: Union[int, float] = Field(...)
    parent_comment_id: Optional[Union[int, float]]=None
    body: str = Field(..., max_length=100)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostIdeas(BaseModel):
    author_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    problem_statement: Optional[str]=None
    proposed_solution: Optional[str]=None
    target_market: Optional[str]=None
    stage: str = Field(..., max_length=20)
    category_id: Optional[Union[int, float]]=None
    upvote_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=100)
    description: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostIdeaTags(BaseModel):
    idea_id: Union[int, float] = Field(...)
    tag_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIdeaTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    idea_id: Union[int, float] = Field(...)
    tag_id: Union[int, float] = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    bio: Optional[str]=None
    skills: Optional[str]=None
    avatar_url: Optional[str]=None
    social_links: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostNotifications(BaseModel):
    user_id: Union[int, float] = Field(...)
    type: str = Field(..., max_length=50)
    reference_id: Union[int, float] = Field(...)
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutIdeasId(BaseModel):
    id: str = Field(..., max_length=100)
    author_id: Union[int, float] = Field(...)
    title: str = Field(..., max_length=255)
    problem_statement: Optional[str]=None
    proposed_solution: Optional[str]=None
    target_market: Optional[str]=None
    stage: str = Field(..., max_length=20)
    category_id: Optional[Union[int, float]]=None
    upvote_count: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    bio: Optional[str]=None
    skills: Optional[str]=None
    avatar_url: Optional[str]=None
    social_links: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutNotificationsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    type: str = Field(..., max_length=50)
    reference_id: Union[int, float] = Field(...)
    is_read: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    name: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: str = Field(..., max_length=100)
    name: str = Field(..., max_length=50)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBookmarks(BaseModel):
    user_id: Union[int, float] = Field(...)
    idea_id: Union[int, float] = Field(...)
    collection_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutBookmarksId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    idea_id: Union[int, float] = Field(...)
    collection_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUpvotesIdQueryParams(BaseModel):
    """Query parameter validation for get_upvotes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUpvotesIdQueryParams(BaseModel):
    """Query parameter validation for delete_upvotes_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIdeaTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_idea_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for get_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetIdeasIdQueryParams(BaseModel):
    """Query parameter validation for get_ideas_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIdeaTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_idea_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteNotificationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_notifications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteIdeasIdQueryParams(BaseModel):
    """Query parameter validation for delete_ideas_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTagsIdQueryParams(BaseModel):
    """Query parameter validation for get_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBookmarksIdQueryParams(BaseModel):
    """Query parameter validation for get_bookmarks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTagsIdQueryParams(BaseModel):
    """Query parameter validation for delete_tags_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBookmarksIdQueryParams(BaseModel):
    """Query parameter validation for delete_bookmarks_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
