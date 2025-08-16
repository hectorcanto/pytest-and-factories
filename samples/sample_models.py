from pydantic import BaseModel


class BasicModel(BaseModel):
    integer: int
    random_integer: int


class NestedModel(BaseModel):
    basic: BasicModel
    values: int | None