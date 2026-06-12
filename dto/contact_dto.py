from pydantic import BaseModel, EmailStr, Field, ConfigDict, field_validator
from datetime import datetime, timezone

from models import Contact

class ContactDTO(BaseModel):
    external_id: str = Field()
    email: EmailStr
    first_name: str = Field()
    last_name: str = Field()
    company: str = Field()
    created_at: datetime = Field()

    model_config = ConfigDict(from_attributes=True)

    @field_validator("external_id", "first_name", "last_name", "company")
    @classmethod
    def not_empty(cls, val: str):
        """
        ensure no empty string
        """
        if val is None:
            raise ValueError("Field cannot be null")
        val = val.strip()
        if not val:
            raise ValueError("Field cannot be empty")
        return val
    
    @field_validator("created_at")
    @classmethod
    def validate_created_at(cls, val: datetime):
        """
        ensure no empty date
        """
        if val is None:
            raise ValueError("created_at cannot be null")
        if val.tzinfo is None:
            val = val.replace(tzinfo=timezone.utc)
        return val
