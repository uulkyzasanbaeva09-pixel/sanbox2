from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from datetime import datetime, timedelta

from database import Base


class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True)
    email = Column(String)
    password_hash = Column(String)
    name = Column(String)
    created_at = Column(DateTime, default=datetime.now())
    update_at = Column(DateTime, default=datetime.now(), onupdate=datetime.now())


# def expire():
#     total_minutes = (datetime.now().time().hour * 60) + datetime.now().time().minute + 10
#     return f'{total_minutes // 60}:{total_minutes % 60}'


def created():
    return (datetime.now().time().hour * 60 * 60) + (datetime.now().time().minute * 60) + datetime.now().time().second


class verification_codes(Base):
    __tablename__ = 'verification_codes'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'))
    code = Column(String)
    expires_at = Column(DateTime, default=datetime.now() + timedelta(minutes=10))
    created_at = Column(Integer, default=created())
    used = Column(Integer, default = 0)

