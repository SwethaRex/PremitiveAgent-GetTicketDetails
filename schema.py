from pydantic import BaseModel
from typing import Optional


class FlightDetails(BaseModel):
    from_: Optional[str] = None
    to: Optional[str] = None
    date: Optional[str] = None
    passengers: Optional[int] = None