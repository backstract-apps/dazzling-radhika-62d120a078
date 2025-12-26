from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def put_agents_id(db: Session, raw_data: schemas.PutAgentsId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Agents)
    query = query.filter(and_(models.Agents.id == id))
    agents_edited_record = query.first()

    if agents_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "full_name": full_name,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(agents_edited_record, key, value)

        db.commit()

        # db.refresh(agents_edited_record)

        agents_edited_record = (
            agents_edited_record.to_dict()
            if hasattr(agents_edited_record, "to_dict")
            else vars(agents_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"agents_edited_record": agents_edited_record},
    }
    return res


async def get_property_images(db: Session):

    query = db.query(models.PropertyImages)

    property_images_all = query.all()
    property_images_all = (
        [new_data.to_dict() for new_data in property_images_all]
        if property_images_all
        else property_images_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"property_images_all": property_images_all},
    }
    return res


async def get_agents(db: Session):

    query = db.query(models.Agents)

    agents_all = query.all()
    agents_all = (
        [new_data.to_dict() for new_data in agents_all] if agents_all else agents_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"agents_all": agents_all},
    }
    return res


async def get_properties(db: Session):

    query = db.query(models.Properties)

    properties_all = query.all()
    properties_all = (
        [new_data.to_dict() for new_data in properties_all]
        if properties_all
        else properties_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"properties_all": properties_all},
    }
    return res


async def get_inquiries(db: Session):

    query = db.query(models.Inquiries)

    inquiries_all = query.all()
    inquiries_all = (
        [new_data.to_dict() for new_data in inquiries_all]
        if inquiries_all
        else inquiries_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_all": inquiries_all},
    }
    return res


async def get_agents_id(db: Session, id: int):

    query = db.query(models.Agents)
    query = query.filter(and_(models.Agents.id == id))

    agents_one = query.first()

    agents_one = (
        (agents_one.to_dict() if hasattr(agents_one, "to_dict") else vars(agents_one))
        if agents_one
        else agents_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"agents_one": agents_one},
    }
    return res


async def get_inquiries_id(db: Session, id: int):

    query = db.query(models.Inquiries)
    query = query.filter(and_(models.Inquiries.id == id))

    inquiries_one = query.first()

    inquiries_one = (
        (
            inquiries_one.to_dict()
            if hasattr(inquiries_one, "to_dict")
            else vars(inquiries_one)
        )
        if inquiries_one
        else inquiries_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_one": inquiries_one},
    }
    return res


async def get_property_images_id(db: Session, id: int):

    query = db.query(models.PropertyImages)
    query = query.filter(and_(models.PropertyImages.id == id))

    property_images_one = query.first()

    property_images_one = (
        (
            property_images_one.to_dict()
            if hasattr(property_images_one, "to_dict")
            else vars(property_images_one)
        )
        if property_images_one
        else property_images_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"property_images_one": property_images_one},
    }
    return res


async def get_properties_id(db: Session, id: int):

    query = db.query(models.Properties)
    query = query.filter(and_(models.Properties.id == id))

    properties_one = query.first()

    properties_one = (
        (
            properties_one.to_dict()
            if hasattr(properties_one, "to_dict")
            else vars(properties_one)
        )
        if properties_one
        else properties_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"properties_one": properties_one},
    }
    return res


async def post_property_images(db: Session, raw_data: schemas.PostPropertyImages):
    property_id: int = raw_data.property_id
    image_url: str = raw_data.image_url
    order_index: int = raw_data.order_index
    is_floorplan: int = raw_data.is_floorplan
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "image_url": image_url,
        "order_index": order_index,
        "property_id": property_id,
        "is_floorplan": is_floorplan,
        "created_at_dt": created_at_dt,
    }
    new_property_images = models.PropertyImages(**record_to_be_added)
    db.add(new_property_images)
    db.commit()
    # db.refresh(new_property_images)
    property_images_inserted_record = new_property_images.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"property_images_inserted_record": property_images_inserted_record},
    }
    return res


async def put_inquiries_id(db: Session, raw_data: schemas.PutInquiriesId):
    id: int = raw_data.id
    property_id: int = raw_data.property_id
    client_name: str = raw_data.client_name
    client_email: str = raw_data.client_email
    message: str = raw_data.message
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Inquiries)
    query = query.filter(and_(models.Inquiries.id == id))
    inquiries_edited_record = query.first()

    if inquiries_edited_record:
        for key, value in {
            "id": id,
            "message": message,
            "client_name": client_name,
            "property_id": property_id,
            "client_email": client_email,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(inquiries_edited_record, key, value)

        db.commit()

        # db.refresh(inquiries_edited_record)

        inquiries_edited_record = (
            inquiries_edited_record.to_dict()
            if hasattr(inquiries_edited_record, "to_dict")
            else vars(inquiries_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_edited_record": inquiries_edited_record},
    }
    return res


async def post_inquiries(db: Session, raw_data: schemas.PostInquiries):
    property_id: int = raw_data.property_id
    client_name: str = raw_data.client_name
    client_email: str = raw_data.client_email
    message: str = raw_data.message
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "message": message,
        "client_name": client_name,
        "property_id": property_id,
        "client_email": client_email,
        "created_at_dt": created_at_dt,
    }
    new_inquiries = models.Inquiries(**record_to_be_added)
    db.add(new_inquiries)
    db.commit()
    # db.refresh(new_inquiries)
    inquiries_inserted_record = new_inquiries.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_inserted_record": inquiries_inserted_record},
    }
    return res


async def post_properties(db: Session, raw_data: schemas.PostProperties):
    agent_id: int = raw_data.agent_id
    address: str = raw_data.address
    price: float = raw_data.price
    property_type: str = raw_data.property_type
    is_published: int = raw_data.is_published
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "price": price,
        "address": address,
        "agent_id": agent_id,
        "is_published": is_published,
        "created_at_dt": created_at_dt,
        "property_type": property_type,
    }
    new_properties = models.Properties(**record_to_be_added)
    db.add(new_properties)
    db.commit()
    # db.refresh(new_properties)
    properties_inserted_record = new_properties.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"properties_inserted_record": properties_inserted_record},
    }
    return res


async def post_agents(db: Session, raw_data: schemas.PostAgents):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    full_name: str = raw_data.full_name
    role: str = raw_data.role
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "role": role,
        "email": email,
        "full_name": full_name,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_agents = models.Agents(**record_to_be_added)
    db.add(new_agents)
    db.commit()
    # db.refresh(new_agents)
    agents_inserted_record = new_agents.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"agents_inserted_record": agents_inserted_record},
    }
    return res


async def put_property_images_id(db: Session, raw_data: schemas.PutPropertyImagesId):
    id: int = raw_data.id
    property_id: int = raw_data.property_id
    image_url: str = raw_data.image_url
    order_index: int = raw_data.order_index
    is_floorplan: int = raw_data.is_floorplan
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.PropertyImages)
    query = query.filter(and_(models.PropertyImages.id == id))
    property_images_edited_record = query.first()

    if property_images_edited_record:
        for key, value in {
            "id": id,
            "image_url": image_url,
            "order_index": order_index,
            "property_id": property_id,
            "is_floorplan": is_floorplan,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(property_images_edited_record, key, value)

        db.commit()

        # db.refresh(property_images_edited_record)

        property_images_edited_record = (
            property_images_edited_record.to_dict()
            if hasattr(property_images_edited_record, "to_dict")
            else vars(property_images_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"property_images_edited_record": property_images_edited_record},
    }
    return res


async def put_properties_id(db: Session, raw_data: schemas.PutPropertiesId):
    id: int = raw_data.id
    agent_id: int = raw_data.agent_id
    address: str = raw_data.address
    price: float = raw_data.price
    property_type: str = raw_data.property_type
    is_published: int = raw_data.is_published
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Properties)
    query = query.filter(and_(models.Properties.id == id))
    properties_edited_record = query.first()

    if properties_edited_record:
        for key, value in {
            "id": id,
            "price": price,
            "address": address,
            "agent_id": agent_id,
            "is_published": is_published,
            "created_at_dt": created_at_dt,
            "property_type": property_type,
        }.items():
            setattr(properties_edited_record, key, value)

        db.commit()

        # db.refresh(properties_edited_record)

        properties_edited_record = (
            properties_edited_record.to_dict()
            if hasattr(properties_edited_record, "to_dict")
            else vars(properties_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"properties_edited_record": properties_edited_record},
    }
    return res


async def delete_inquiries_id(db: Session, id: int):

    query = db.query(models.Inquiries)
    query = query.filter(and_(models.Inquiries.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        inquiries_deleted = record_to_delete.to_dict()
    else:
        inquiries_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"inquiries_deleted": inquiries_deleted},
    }
    return res


async def delete_property_images_id(db: Session, id: int):

    query = db.query(models.PropertyImages)
    query = query.filter(and_(models.PropertyImages.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        property_images_deleted = record_to_delete.to_dict()
    else:
        property_images_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"property_images_deleted": property_images_deleted},
    }
    return res


async def delete_properties_id(db: Session, id: int):

    query = db.query(models.Properties)
    query = query.filter(and_(models.Properties.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        properties_deleted = record_to_delete.to_dict()
    else:
        properties_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"properties_deleted": properties_deleted},
    }
    return res


async def delete_agents_id(db: Session, id: int):

    query = db.query(models.Agents)
    query = query.filter(and_(models.Agents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        agents_deleted = record_to_delete.to_dict()
    else:
        agents_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"agents_deleted": agents_deleted},
    }
    return res
