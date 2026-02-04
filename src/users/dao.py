from datetime import datetime
from sqlalchemy import Column, DateTime
from sqlmodel import SQLModel, Field
from typing import Optional


class User(SQLModel, table=True):

    __tablename__ = "user"

    id: Optional[int] = Field(default=None, primary_key=True)

    customer_name: str                    # Customer name
    mobile_number: str                    # Customer mobile
    address: str                          # Customer address

    order_details: str                    # What order he placed (string/json text)
    order_date: datetime = Field(default_factory=datetime.utcnow)

    created_by: Optional[str]
    modified_by: Optional[str]

    is_active: bool = Field(default=True)
    created_on: datetime = Field(default_factory=datetime.utcnow)

    modified_on: Optional[datetime] = Field(
        sa_column=Column(
            "modified_on",
            DateTime,
            default=datetime.utcnow,
            onupdate=datetime.utcnow,
        )
    )

    class Config:
        orm_mode = True

