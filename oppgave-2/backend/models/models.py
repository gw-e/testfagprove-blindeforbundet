from pydantic import BaseModel, HttpUrl, Field, config
from typing import Optional
from datetime import datetime, timezone
import uuid
from bson import ObjectId

class Event(BaseModel):
    id: uuid.UUID = Field(default_factory=uuid.uuid4)
    title: str
    img_url: Optional[str] = None
    img_info: Optional[str] = None
    start_date: datetime
    end_date: datetime
    deadline: Optional[datetime] = None
    place: str
    address: str
    organizer: str 
    spots: Optional[int] = None
    registered: Optional[int] = 0
    age_limit_min: Optional[int] = None
    age_limit_max: Optional[int] = None
    info_text: str
    contact_tlf: str


class Registration(BaseModel):
    id: uuid.UUID = Field(default_factory=uuid.uuid4)
    event_id: str
    name: str
    email: str
    age: int
    additional_info: Optional[str] = None
    timestamp: datetime = datetime.now()

    