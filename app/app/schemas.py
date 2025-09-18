from enum import StrEnum

# -------------------------- REQUEST MODELS --------------------------------- #


class RequestActionType(StrEnum):
    ASSETS = "assets"
    SUBSCRIBE = "subscribe"


# ------------------------- RESPONSE MODELS --------------------------------- #


class ResponseActionType(StrEnum):
    ASSETS = "assets"
    ASSET_HISTORY = "asset_history"
    POINT = "point"
