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


class Profiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    niche: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None


class ReadProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    niche: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class BrandDeals(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    brand_name: Optional[str]=None
    deal_value: Optional[float]=None
    platform: Optional[str]=None
    status: Optional[str]=None


class ReadBrandDeals(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    brand_name: Optional[str]=None
    deal_value: Optional[float]=None
    platform: Optional[str]=None
    status: Optional[str]=None
    class Config:
        from_attributes = True


class TradeRequests(BaseModel):
    sender_id: Optional[Union[int, float]]=None
    offered_deal_id: Optional[Union[int, float]]=None
    requested_deal_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadTradeRequests(BaseModel):
    sender_id: Optional[Union[int, float]]=None
    offered_deal_id: Optional[Union[int, float]]=None
    requested_deal_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Messages(BaseModel):
    trade_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadMessages(BaseModel):
    trade_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostBrandDeals(BaseModel):
    profile_id: Optional[Union[int, float]]=None
    brand_name: Optional[str]=None
    deal_value: Optional[Any]=None
    platform: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PutBrandDealsId(BaseModel):
    id: Union[int, float] = Field(...)
    profile_id: Optional[Union[int, float]]=None
    brand_name: Optional[str]=None
    deal_value: Optional[Any]=None
    platform: Optional[str]=None
    status: Optional[str]=None

    class Config:
        from_attributes = True



class PostTradeRequests(BaseModel):
    sender_id: Optional[Union[int, float]]=None
    offered_deal_id: Optional[Union[int, float]]=None
    requested_deal_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutTradeRequestsId(BaseModel):
    id: Union[int, float] = Field(...)
    sender_id: Optional[Union[int, float]]=None
    offered_deal_id: Optional[Union[int, float]]=None
    requested_deal_id: Optional[Union[int, float]]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMessages(BaseModel):
    trade_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutMessagesId(BaseModel):
    id: Union[int, float] = Field(...)
    trade_id: Optional[Union[int, float]]=None
    sender_id: Optional[Union[int, float]]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    niche: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    full_name: Optional[str]=None
    niche: Optional[str]=None
    is_verified: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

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


class GetBrandDealsIdQueryParams(BaseModel):
    """Query parameter validation for get_brand_deals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBrandDealsIdQueryParams(BaseModel):
    """Query parameter validation for delete_brand_deals_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetTradeRequestsIdQueryParams(BaseModel):
    """Query parameter validation for get_trade_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteTradeRequestsIdQueryParams(BaseModel):
    """Query parameter validation for delete_trade_requests_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMessagesIdQueryParams(BaseModel):
    """Query parameter validation for get_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteMessagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_messages_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
