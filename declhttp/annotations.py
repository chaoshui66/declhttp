from dataclasses import dataclass
from typing import Any, Callable

from declhttp.constants import ParamType

__all__ = (
    "QueryOption",
    "PathOption",
    "CookieOption",
    "BodyOption",
    "FormOption",
    "FileOption",
    "HeaderOption",
    "Query",
    "Path",
    "Cookie",
    "Body",
    "Form",
    "File",
    "Header",
)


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
    default: Any = None
    default_factory: Callable[[], Any] = lambda: None
    media_type: str = "application/json"


def Body(
    default: Any = None,
    default_factory: Callable[[], Any] = lambda: None,
    media_type: str = "application/json",
) -> Any:
    return BodyOption(
        default=default,
        default_factory=default_factory,
        media_type=media_type,
    )


@dataclass(slots=True)
class FormOption(BodyOption):
    media_type: str = "application/x-www-form-urlencoded"


def Form(
    default: Any = None,
    default_factory: Callable[[], Any] = lambda: None,
) -> Any:
    return FormOption(
        default=default,
        default_factory=default_factory,
    )


@dataclass(slots=True)
class FileOption(BodyOption):
    media_type: str = "multipart/form-data"
    filename: str | None = None
    content_type: str | None = None


def File(
    filename: str | None = None,
    content_type: str | None = None,
) -> Any:
    return FileOption(
        filename=filename,
        content_type=content_type,
    )


@dataclass(slots=True)
class HeaderOption(AnnotationOption):
    param_type: ParamType = ParamType.header
    alias: str | None = None
    default: Any = None
    default_factory: Callable[[], Any] = lambda: None


def Header(
    alias: str | None = None,
    default: Any = None,
    default_factory: Callable[[], Any] = lambda: None,
) -> Any:
    return HeaderOption(
        alias=alias,
        default=default,
        default_factory=default_factory,
    )
