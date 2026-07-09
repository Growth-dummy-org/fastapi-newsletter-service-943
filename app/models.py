from pydantic import BaseModel


class Newsletter(BaseModel):
    id: int
    name: str
    done: bool = False
    notes: str | None = None
