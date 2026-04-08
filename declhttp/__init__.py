from declhttp.annotations import Cookie, Path, Query
from declhttp.client import Client
from declhttp.decorators import (delete, get, head, options, patch, post, put,
                                 trace)

__all__ = [
    "Client",
    "get",
    "post",
    "put",
    "delete",
    "patch",
    "options",
    "head",
    "trace",
    "Query",
    "Path",
    "Cookie"
]
