from pydantic import BaseModel

from .value_objects import Address


class User(BaseModel):
    first_name: str
    last_name: str
    address: Address
