from pydantic import BaseModel, field_validator


class InputSchemaV1(BaseModel):
    x_coordinate: float
    y_coordinate: float
    body_part: str
    situation: str

    @field_validator
    @classmethod
    def check_body_part(self, body_part):
    
        if body_part not in ["Left Foot", "Right Foot"]:
            raise ValueError("Invalid Body Part")

    @field_validator
    @classmethod
    def check_body_part(self, situation):

        if situation not in ["Open Play", "From Corner", "Set Piece", "Direct Freekick"]:
            raise ValueError("Invalid Situation")