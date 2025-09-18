import datetime as dt

from db.postgres.models import Asset, Point


def dt_after(seconds: int) -> dt.datetime:
    return dt.datetime(
        2025, 1, 1, 0, 0, 0, tzinfo=dt.timezone.utc
    ) + dt.timedelta(seconds=seconds)


MOCK_ASSETS = [
    Asset(id=1, symbol="EURUSD"),
    Asset(id=2, symbol="USDJPY"),
    Asset(id=3, symbol="GBPUSD"),
]

MOCK_POINTS = [
    Point(
        asset=asset,
        asset_id=asset.id,
        timestamp=dt_after(i),
        value=asset.id + (i / 2),
    )
    for i in range(3)
    for asset in MOCK_ASSETS
]

MOCK_FRESH_POINTS = MOCK_POINTS[-len(MOCK_POINTS) // len(MOCK_ASSETS) :]
