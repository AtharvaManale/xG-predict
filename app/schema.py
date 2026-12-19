from pydantic import BaseModel


class InputSchema(BaseModel):
    x_coordinate: float
    y_coordinate: float
    body_part: str
    situation: str