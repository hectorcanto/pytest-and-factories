"""User relate models"""
from sqlalchemy import (
    Column,
    Date,
    DateTime,
    ForeignKey,
    func,
    String,
)
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from .db_base import Base

MAX_URL_LENGTH = 8000


class User(Base):
    """Basic user definition, no personal data, usable for multiple purposes"""

    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True)
    # TODO have id (incremental pk) and public ID (UUID indexed)
    email = Column(String(320), unique=True, index=True)
    # NOTE that email is not encrypted
    created_at = Column(DateTime, nullable=False, server_default=func.now())
    updated_at = Column(
        DateTime, nullable=True, onupdate=func.now(), doc="last update, star as null"
    )
    deleted_at = Column(DateTime, default=None)
    # profile back reference from ProfileAhead
    profile = relationship("ProfileAhead", backref="user", uselist=False)

    def __repr__(self):
        return f"<User:{self.email}>"


class UserProfile(Base):
    """Profile of the User"""

    __tablename__ = "user_profiles"

    id = Column(UUID(as_uuid=True), ForeignKey(User.id), primary_key=True)

    display_name = Column(String(128), unique=True)
    avatar = Column(String(MAX_URL_LENGTH))
    # TODO consider nullable, as it is easier for manual interaction with API
    birthdate = Column(Date)
    country_code = Column(String(3), doc="representing user nationality ISO 3166 alpha3")
    language_code = Column(String(3), doc="user preferred language ISO 639-3")

    #posts = relationship("AheadPost", back_populates="user", doc="owned posts")
    #liked_posts = relationship(
    #    "AheadPost", secondary="associated_liked_posts", back_populates="liker_list"
    #)

    def __repr__(self):
        return f"<Profile:{self.display_name}>"