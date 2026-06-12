from typing import Optional
from pydantic import BaseModel, Field, model_validator

class ContactSearchQueryDTO(BaseModel):
    first_name: Optional[str] = Field(default=None)
    last_name: Optional[str] = Field(default=None)
    email: Optional[str] = Field(default=None)

    @model_validator(mode="after")
    def at_least_one_field(cls, values):
        if not (values.first_name or values.last_name or values.email):
            raise ValueError("At least one first_name, last_name or email must be provided")
        return 
