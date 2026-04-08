from dataclasses import dataclass
from typing import Any, Callable

from declhttp.constants import ParamType


@dataclass(slots=True)
class AnnotationOption:
    """
    Base class for all annotation options.
    """
    param_type: ParamType


@dataclass(slots=True)
class QueryOption(AnnotationOption):
    param_type: ParamType = ParamType.query
    alias: str | None = None
    default: Any = None
    default_factory: Callable[[], Any] = lambda: None


def Query(
    alias: str | None = None,
    default: Any = None,
    default_factory: Callable[[], Any] = lambda: None,
) -> Any:
    return QueryOption(
        alias=alias,
        default=default,
        default_factory=default_factory
    )


@dataclass(slots=True)
class PathOption(AnnotationOption):
    param_type: ParamType = ParamType.path
    alias: str | None = None
    default: Any = None
    default_factory: Callable[[], Any] = lambda: None


def Path(
    alias: str | None = None,
    default: Any = None,
    default_factory: Callable[[], Any] = lambda: None,
) -> Any:
    return PathOption(
        alias=alias,
        default=default,
        default_factory=default_factory,
    )


@dataclass(slots=True)
class CookieOption(AnnotationOption):
    param_type: ParamType = ParamType.cookie
    alias: str | None = None
    default: Any = None
    default_factory: Callable[[], Any] = lambda: None


def Cookie(
    alias: str | None = None,
    default: Any = None,
    default_factory: Callable[[], Any] = lambda: None,
) -> Any:
    return CookieOption(
        alias=alias,
        default=default,
        default_factory=default_factory,
    )


@dataclass(slots=True)
class BodyOption(AnnotationOption):
    param_type: ParamType = ParamType.body
    type_: type[Any] | None = None
    default: Any = None
    default_factory: Callable[[], Any] = lambda: None
    media_type: str = "application/json"


@dataclass(slots=True)
class HeaderOption(AnnotationOption):
    param_type: ParamType = ParamType.header
    alias: str | None = None
    default: Any = None
    default_factory: Callable[[], Any] = lambda: None
