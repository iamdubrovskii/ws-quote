from datetime import datetime
from decimal import Decimal

from sqlalchemy import (
    TIMESTAMP,
    ForeignKey,
    Numeric,
    PrimaryKeyConstraint,
    String,
)
from sqlalchemy.orm import (
    Mapped,
    declarative_base,
    mapped_column,
    relationship,
)

Base = declarative_base()


class Asset(Base):
    __tablename__ = "asset"

    id: Mapped[int] = mapped_column(primary_key=True)
    symbol: Mapped[str] = mapped_column(String(20), unique=True)

    # Relationship to points
    points: Mapped[list["Point"]] = relationship(back_populates="asset")


class Point(Base):
    __tablename__ = "point"

    asset_id: Mapped[int] = mapped_column(
        ForeignKey("asset.id", ondelete="CASCADE"),
        primary_key=True,
    )
    timestamp: Mapped[datetime] = mapped_column(
        TIMESTAMP(timezone=True),
        primary_key=True,
    )

    # Numeric type for best precision to cover all possible quote prices
    value: Mapped[Decimal] = mapped_column(Numeric(19, 8))

    # Relationship to asset
    asset: Mapped["Asset"] = relationship(back_populates="points")

    __table_args__ = (
        # Set the order of composite primary key (bonus: unique constraint)
        PrimaryKeyConstraint("asset_id", "timestamp"),
    )
