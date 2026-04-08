from enum import Enum

__all__ = ["ParamType"]


class ParamType(Enum):
    query = "query"
    header = "header"
    path = "path"
    cookie = "cookie"
    body = "body"
