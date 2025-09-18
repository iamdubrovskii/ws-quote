from app.schemas import RequestActionType

from .assets import AssetsAction
from .base import BaseAction
from .subscribe import SubscribeAction

# ================================ MAPPER =================================== #


REQUEST_ACTION_TYPE2ACTION_CLASS: dict[RequestActionType, type[BaseAction]] = {
    RequestActionType.ASSETS: AssetsAction,
    RequestActionType.SUBSCRIBE: SubscribeAction,
}


# ================================ GETTER =================================== #


def get_action_class_by_request_action_type(
    action_type: RequestActionType,
) -> type[BaseAction]:
    return REQUEST_ACTION_TYPE2ACTION_CLASS[action_type]
