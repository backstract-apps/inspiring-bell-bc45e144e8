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
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_wishes(request: Request, db: Session):

    query = db.query(models.Wishes)

    wishes_all = query.all()
    wishes_all = (
        [new_data.to_dict() for new_data in wishes_all] if wishes_all else wishes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishes_all": wishes_all},
    }
    return res


async def get_wish_contents(request: Request, db: Session):

    query = db.query(models.WishContents)

    wish_contents_all = query.all()
    wish_contents_all = (
        [new_data.to_dict() for new_data in wish_contents_all]
        if wish_contents_all
        else wish_contents_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wish_contents_all": wish_contents_all},
    }
    return res


async def get_wish_contents_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.WishContents)
    query = query.filter(and_(models.WishContents.id == id))

    wish_contents_one = query.first()

    wish_contents_one = (
        (
            wish_contents_one.to_dict()
            if hasattr(wish_contents_one, "to_dict")
            else vars(wish_contents_one)
        )
        if wish_contents_one
        else wish_contents_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wish_contents_one": wish_contents_one},
    }
    return res


async def get_wishes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Wishes)
    query = query.filter(and_(models.Wishes.id == id))

    wishes_one = query.first()

    wishes_one = (
        (wishes_one.to_dict() if hasattr(wishes_one, "to_dict") else vars(wishes_one))
        if wishes_one
        else wishes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishes_one": wishes_one},
    }
    return res


async def post_wishes(
    request: Request,
    db: Session,
    raw_data: schemas.PostWishes,
):
    creator_id: Union[int, float] = raw_data.creator_id
    slug: str = raw_data.slug
    recipient_name: str = raw_data.recipient_name
    is_published: Union[int, float] = raw_data.is_published
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "slug": slug,
        "creator_id": creator_id,
        "is_published": is_published,
        "created_at_dt": created_at_dt,
        "recipient_name": recipient_name,
    }
    new_wishes = models.Wishes(**record_to_be_added)
    db.add(new_wishes)
    db.commit()
    # db.refresh(new_wishes)
    wishes_inserted_record = new_wishes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishes_inserted_record": wishes_inserted_record},
    }
    return res


async def put_wishes_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWishesId,
):
    id: Union[int, float] = raw_data.id
    creator_id: Union[int, float] = raw_data.creator_id
    slug: str = raw_data.slug
    recipient_name: str = raw_data.recipient_name
    is_published: Union[int, float] = raw_data.is_published
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Wishes)
    query = query.filter(and_(models.Wishes.id == id))
    wishes_edited_record = query.first()

    if wishes_edited_record:
        for key, value in {
            "id": id,
            "slug": slug,
            "creator_id": creator_id,
            "is_published": is_published,
            "created_at_dt": created_at_dt,
            "recipient_name": recipient_name,
        }.items():
            setattr(wishes_edited_record, key, value)

        db.commit()

        # db.refresh(wishes_edited_record)

        wishes_edited_record = (
            wishes_edited_record.to_dict()
            if hasattr(wishes_edited_record, "to_dict")
            else vars(wishes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishes_edited_record": wishes_edited_record},
    }
    return res


async def delete_wishes_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Wishes)
    query = query.filter(and_(models.Wishes.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        wishes_deleted = record_to_delete.to_dict()
    else:
        wishes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wishes_deleted": wishes_deleted},
    }
    return res


async def post_wish_contents(
    request: Request,
    db: Session,
    raw_data: schemas.PostWishContents,
):
    wish_id: Union[int, float] = raw_data.wish_id
    message: str = raw_data.message
    photo_url: str = raw_data.photo_url
    theme_id: str = raw_data.theme_id
    music_id: str = raw_data.music_id

    record_to_be_added = {
        "message": message,
        "wish_id": wish_id,
        "music_id": music_id,
        "theme_id": theme_id,
        "photo_url": photo_url,
    }
    new_wish_contents = models.WishContents(**record_to_be_added)
    db.add(new_wish_contents)
    db.commit()
    # db.refresh(new_wish_contents)
    wish_contents_inserted_record = new_wish_contents.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wish_contents_inserted_record": wish_contents_inserted_record},
    }
    return res


async def put_wish_contents_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutWishContentsId,
):
    id: Union[int, float] = raw_data.id
    wish_id: Union[int, float] = raw_data.wish_id
    message: str = raw_data.message
    photo_url: str = raw_data.photo_url
    theme_id: str = raw_data.theme_id
    music_id: str = raw_data.music_id

    query = db.query(models.WishContents)
    query = query.filter(and_(models.WishContents.id == id))
    wish_contents_edited_record = query.first()

    if wish_contents_edited_record:
        for key, value in {
            "id": id,
            "message": message,
            "wish_id": wish_id,
            "music_id": music_id,
            "theme_id": theme_id,
            "photo_url": photo_url,
        }.items():
            setattr(wish_contents_edited_record, key, value)

        db.commit()

        # db.refresh(wish_contents_edited_record)

        wish_contents_edited_record = (
            wish_contents_edited_record.to_dict()
            if hasattr(wish_contents_edited_record, "to_dict")
            else vars(wish_contents_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wish_contents_edited_record": wish_contents_edited_record},
    }
    return res


async def delete_wish_contents_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.WishContents)
    query = query.filter(and_(models.WishContents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        wish_contents_deleted = record_to_delete.to_dict()
    else:
        wish_contents_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"wish_contents_deleted": wish_contents_deleted},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "created_at_dt": created_at_dt,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res
