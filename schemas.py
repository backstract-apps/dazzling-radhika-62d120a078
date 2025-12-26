from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Agents(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadAgents(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Properties(BaseModel):
    agent_id: Optional[int]=None
    address: Optional[str]=None
    price: Optional[float]=None
    property_type: Optional[str]=None
    is_published: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadProperties(BaseModel):
    agent_id: Optional[int]=None
    address: Optional[str]=None
    price: Optional[float]=None
    property_type: Optional[str]=None
    is_published: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Inquiries(BaseModel):
    property_id: Optional[int]=None
    client_name: Optional[str]=None
    client_email: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadInquiries(BaseModel):
    property_id: Optional[int]=None
    client_name: Optional[str]=None
    client_email: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class PropertyImages(BaseModel):
    property_id: Optional[int]=None
    image_url: Optional[str]=None
    order_index: Optional[int]=None
    is_floorplan: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadPropertyImages(BaseModel):
    property_id: Optional[int]=None
    image_url: Optional[str]=None
    order_index: Optional[int]=None
    is_floorplan: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutAgentsId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPropertyImages(BaseModel):
    property_id: Optional[int]=None
    image_url: Optional[str]=None
    order_index: Optional[int]=None
    is_floorplan: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutInquiriesId(BaseModel):
    id: int = Field(...)
    property_id: Optional[int]=None
    client_name: Optional[str]=None
    client_email: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostInquiries(BaseModel):
    property_id: Optional[int]=None
    client_name: Optional[str]=None
    client_email: Optional[str]=None
    message: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProperties(BaseModel):
    agent_id: Optional[int]=None
    address: Optional[str]=None
    price: Optional[Any]=None
    property_type: Optional[str]=None
    is_published: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostAgents(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    full_name: Optional[str]=None
    role: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPropertyImagesId(BaseModel):
    id: int = Field(...)
    property_id: Optional[int]=None
    image_url: Optional[str]=None
    order_index: Optional[int]=None
    is_floorplan: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPropertiesId(BaseModel):
    id: int = Field(...)
    agent_id: Optional[int]=None
    address: Optional[str]=None
    price: Optional[Any]=None
    property_type: Optional[str]=None
    is_published: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetAgentsIdQueryParams(BaseModel):
    """Query parameter validation for get_agents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetInquiriesIdQueryParams(BaseModel):
    """Query parameter validation for get_inquiries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPropertyImagesIdQueryParams(BaseModel):
    """Query parameter validation for get_property_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPropertiesIdQueryParams(BaseModel):
    """Query parameter validation for get_properties_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteInquiriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_inquiries_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePropertyImagesIdQueryParams(BaseModel):
    """Query parameter validation for delete_property_images_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePropertiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_properties_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAgentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_agents_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
