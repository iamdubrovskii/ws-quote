from datetime import datetime
from decimal import Decimal
from functools import cached_property

from pydantic import BaseModel, Field, computed_field

# ---------------------------- PUBLISH MODELS ------------------------------- #


class PointPartialPub(BaseModel):
    asset_id: int
    symbol: str = Field(validation_alias="Symbol")

    # Bid and Ask are only taken to compute value, they are not used for pub
    bid: Decimal = Field(validation_alias="Bid", repr=False, exclude=True)
    ask: Decimal = Field(validation_alias="Ask", repr=False, exclude=True)

    @computed_field
    @cached_property
    def value(self) -> Decimal:
        return (self.bid + self.ask) / Decimal(2)


class PointsCompactPub(BaseModel):
    points: list[PointPartialPub]
    timestamp: datetime


# -------------------------- SUBSCRIBE MODELS ------------------------------- #


class PointPartialSub(BaseModel):
    asset_id: int
    symbol: str
    value: Decimal


class PointsCompactSub(BaseModel):
    points: list[PointPartialSub]
    timestamp: datetime
