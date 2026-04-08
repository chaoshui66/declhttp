import inspect
from dataclasses import dataclass, field
from typing import (Annotated, Any, Callable, get_args, get_origin,
                    get_type_hints)

from declhttp.annotations import (AnnotationOption, BodyOption, CookieOption,
                                  HeaderOption, PathOption, QueryOption)
from declhttp.decorators import FunctionOption

__all__ = [
    "RequestSpec",
    "parse_func_options",
]

@dataclass(slots=True, frozen=True)
class RequestSpec:
    func_option: FunctionOption
    path_options: dict[str, PathOption] = field(default_factory=dict)
    query_options: dict[str, QueryOption] = field(default_factory=dict)
    header_options: dict[str, HeaderOption] = field(default_factory=dict)
    cookie_options: dict[str, CookieOption] = field(default_factory=dict)
    body_options: dict[str, BodyOption] = field(default_factory=dict)
    response_type: type[Any] | None = field(default=None)


def parse_func_options(func: Callable[..., Any], func_option: FunctionOption) -> RequestSpec:
    hints = get_type_hints(func, include_extras=True)
    response_type = hints.get("return")

    path_options: dict[str, PathOption] = {}
    query_options: dict[str, QueryOption] = {}
    header_options: dict[str, HeaderOption] = {}
    cookie_options: dict[str, CookieOption] = {}
    body_options: dict[str, BodyOption] = {}

    sig = inspect.signature(func)
    for name, param in sig.parameters.items():
        if name == "self":
            continue

        hint = hints.get(name)
        option: AnnotationOption | None = None

        if hint is not None and get_origin(hint) is Annotated:
            for metadata in get_args(hint)[1:]:
                if isinstance(metadata, AnnotationOption):
                    option = metadata
                    break

        if option is None and isinstance(param.default, AnnotationOption):
            option = param.default

        if option is None:
            continue

        if isinstance(option, PathOption):
            path_options[name] = option
        elif isinstance(option, QueryOption):
            query_options[name] = option
        elif isinstance(option, HeaderOption):
            header_options[name] = option
        elif isinstance(option, CookieOption):
            cookie_options[name] = option
        elif isinstance(option, BodyOption):
            body_options[name] = option

    return RequestSpec(
        func_option=func_option,
        path_options=path_options,
        query_options=query_options,
        header_options=header_options,
        cookie_options=cookie_options,
        body_options=body_options,
        response_type=response_type,
    )
