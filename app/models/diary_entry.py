# IMPORTS
from datetime import datetime
from sqlalchemy import DateTime, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column
from app.extensions import db

# CLASS: DIARY ENTRY
class DiaryEntry(db.Model):

    # DEFINE TABLE NAME
    __tablename__ = "diary_entry"

    # ID ATTRIBUTE
    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    # TITLE ATTRIBUTE
    title: Mapped[str] = mapped_column(
        Text,
        nullable=False
    )

    # TEXT ATTRIBUTE
    text: Mapped[str] = mapped_column(
        Text, nullable=False
    )

    # CREATION DATE ATTRIBUTE
    creation_date: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    # CREATION DATE LABEL ATTRIBUTE
    creation_date_label: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )
