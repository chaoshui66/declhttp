from dataclasses import dataclass
from http import HTTPMethod
from typing import Any, Callable

__all__ = [
    "get",
    "post",
    "put",
    "delete",
    "patch",
    "options",
    "head",
    "trace",
    "FunctionOption"
]


@dataclass(slots=True, frozen=True)
class FunctionOption:
    method: str
    path: str
    timeout: tuple[float, float] | None = None
    headers: dict[str, str] | None = None
    cookies: dict[str, str] | None = None


def _method_decorator(
    method: str,
    path: str,
    timeout: tuple[float, float] | None = None,
    headers: dict[str, str] | None = None,
    cookies: dict[str, str] | None = None,
):
    def decorator(func):
        func.__dh_func_level_option = FunctionOption(method, path, timeout, headers, cookies)
        return func
    return decorator


def get(path: str, *args, **kwargs) -> Callable[..., Any]:
    return _method_decorator(HTTPMethod.GET.value, path, *args, **kwargs)


def post(path: str, *args, **kwargs) -> Callable[..., Any]:
    return _method_decorator(HTTPMethod.POST.value, path, *args, **kwargs)


def put(path: str, *args, **kwargs) -> Callable[..., Any]:
    return _method_decorator(HTTPMethod.PUT.value, path, *args, **kwargs)


def delete(path: str, *args, **kwargs) -> Callable[..., Any]:
    return _method_decorator(HTTPMethod.DELETE.value, path, *args, **kwargs)


def patch(path: str, *args, **kwargs) -> Callable[..., Any]:
    return _method_decorator(HTTPMethod.PATCH.value, path, *args, **kwargs)


def options(path: str, *args, **kwargs) -> Callable[..., Any]:
    return _method_decorator(HTTPMethod.OPTIONS.value, path, *args, **kwargs)


def head(path: str, *args, **kwargs) -> Callable[..., Any]:
    return _method_decorator(HTTPMethod.HEAD.value, path, *args, **kwargs)


def trace(path: str, *args, **kwargs) -> Callable[..., Any]:
    return _method_decorator(HTTPMethod.TRACE.value, path, *args, **kwargs)
