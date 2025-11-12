from pydantic import BaseModel


class EachEventType(BaseModel):
    title: str
    date: str