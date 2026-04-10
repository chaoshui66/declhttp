import inspect
from dataclasses import dataclass, field
from typing import (Annotated, Any, Callable, get_args, get_origin,
                    get_type_hints)

from aiohttp import ClientSession
from aiohttp.client import ClientTimeout

from declhttp.annotations import (AnnotationOption, BodyOption, CookieOption,
                                  HeaderOption, PathOption, QueryOption)
from declhttp.decorators import FunctionOption
from declhttp.exceptions import RequestBuildError

__all__ = [
    "RequestSpec",
    "PreparedRequest",
    "parse_func_options",
    "build_prepared_request",
    "send_request_aiohttp",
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

@dataclass(slots=True, frozen=True)
class PreparedRequest:
    method: str
    url: str
    params: dict[str, str | list[str]] | None = None
    headers: dict[str, str] | None = None
    cookies: dict[str, str] | None = None
    json_body: Any = None
    data: Any = None
    timeout: tuple[float, float] | None = None


def build_prepared_request(
    request_spec: RequestSpec,
    base_url: str,
    **kwargs,
) -> PreparedRequest:
    func_option = request_spec.func_option

    path = _build_path_from_options(func_option.path, request_spec.path_options, kwargs)
    url = base_url.rstrip("/") + "/" + path.lstrip("/")

    params = _build_query_from_options(request_spec.query_options, kwargs) or None
    headers = _build_headers_from_options(func_option, request_spec.header_options, kwargs) or None
    cookies = _build_cookies_from_options(func_option, request_spec.cookie_options, kwargs) or None

    json_body, data = _build_body_from_options(request_spec.body_options, kwargs)

    return PreparedRequest(
        method=func_option.method,
        url=url,
        params=params,
        headers=headers,
        cookies=cookies,
        json_body=json_body,
        data=data,
        timeout=func_option.timeout,
    )


async def send_request_aiohttp(
    prepared: PreparedRequest,
    session: ClientSession,
):
    timeout = None
    if prepared.timeout is not None:
        connect, total = prepared.timeout
        timeout = ClientTimeout(total=total, connect=connect)

    return await session.request(
        method=prepared.method,
        url=prepared.url,
        params=prepared.params,
        headers=prepared.headers,
        cookies=prepared.cookies,
        json=prepared.json_body,
        data=prepared.data,
        timeout=timeout,
    )


def _resolve_value(param_name: str, option, kwargs: dict[str, Any], *, required: bool = False) -> Any:
    value = kwargs.get(param_name)
    if value is not None:
        return value
    if option.default is not None:
        return option.default
    if option.default_factory is not None:
        return option.default_factory()
    if required:
        raise RequestBuildError(f"Parameter '{param_name}' has no value and no default")
    return None


def _build_path_from_options(path: str, options: dict[str, PathOption], kwargs: dict[str, Any]) -> str:
    for param_name, option in options.items():
        placeholder = option.alias or param_name
        value = _resolve_value(param_name, option, kwargs, required=True)
        try:
            path = path.replace(f"{{{placeholder}}}", str(value))
        except Exception as e:
            raise RequestBuildError(f"Build path failed, name: {placeholder}, value: {value}") from e
    return path


def _build_query_from_options(
    options: dict[str, QueryOption],
    kwargs: dict[str, Any],
) -> dict[str, str | list[str]]:
    params: dict[str, str | list[str]] = {}
    for param_name, option in options.items():
        value = _resolve_value(param_name, option, kwargs)
        if value is None:
            continue
        key = option.alias or param_name
        params[key] = str(value)
    return params


def _build_headers_from_options(
    func_option: FunctionOption,
    options: dict[str, HeaderOption],
    kwargs: dict[str, Any],
) -> dict[str, str]:
    headers: dict[str, str] = {}
    if func_option.headers:
        headers.update(func_option.headers)
    for param_name, option in options.items():
        value = _resolve_value(param_name, option, kwargs)
        if value is None:
            continue
        key = option.alias or param_name
        headers[key] = str(value)
    return headers


def _build_cookies_from_options(
    func_option: FunctionOption,
    options: dict[str, CookieOption],
    kwargs: dict[str, Any],
) -> dict[str, str]:
    cookies: dict[str, str] = {}
    if func_option.cookies:
        cookies.update(func_option.cookies)
    for param_name, option in options.items():
        value = _resolve_value(param_name, option, kwargs)
        if value is None:
            continue
        key = option.alias or param_name
        cookies[key] = str(value)
    return cookies


def _build_body_from_options(
    options: dict[str, BodyOption],
    kwargs: dict[str, Any],
) -> tuple[Any, Any]:
    """Returns (json_body, data). At most one is non-None."""
    if not options:
        return None, None

    if len(options) == 1:
        param_name, option = next(iter(options.items()))
        value = _resolve_value(param_name, option, kwargs)
        if value is None:
            return None, None
        if option.media_type == "application/json":
            return value, None
        return None, value

    body: dict[str, Any] = {}
    media_type = "application/json"
    for param_name, option in options.items():
        value = _resolve_value(param_name, option, kwargs)
        if value is None:
            continue
        key = param_name
        body[key] = value
        media_type = option.media_type

    if not body:
        return None, None
    if media_type == "application/json":
        return body, None
    return None, body
