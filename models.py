from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Agents(Base):
    __tablename__ = 'agents'
    id = Column(Integer, primary_key=True, autoincrement=True )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    full_name = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Properties(Base):
    __tablename__ = 'properties'
    id = Column(Integer, primary_key=True, autoincrement=True )
    agent_id = Column(Integer, primary_key=False )
    address = Column(String, primary_key=False )
    price = Column(Float, primary_key=False )
    property_type = Column(String, primary_key=False )
    is_published = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class Inquiries(Base):
    __tablename__ = 'inquiries'
    id = Column(Integer, primary_key=True, autoincrement=True )
    property_id = Column(Integer, primary_key=False )
    client_name = Column(String, primary_key=False )
    client_email = Column(String, primary_key=False )
    message = Column(String, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


class PropertyImages(Base):
    __tablename__ = 'property_images'
    id = Column(Integer, primary_key=True, autoincrement=True )
    property_id = Column(Integer, primary_key=False )
    image_url = Column(String, primary_key=False )
    order_index = Column(Integer, primary_key=False )
    is_floorplan = Column(Integer, primary_key=False )
    created_at_dt = Column(DateTime, primary_key=False )


