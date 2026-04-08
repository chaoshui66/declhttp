from dataclasses import dataclass
from typing import Annotated, Any, Callable

import pytest

from declhttp.annotations import Path, Query
from declhttp.decorators import FunctionOption, get, post
from declhttp.helper import RequestSpec, parse_func_options


@dataclass
class ParseFuncOptionsTestCase:
    name: str
    func: Callable[..., Any]
    expected: RequestSpec


@get("/api/v1/example/{example_id}")
async def get_example_1(
    self,
    example_id: Annotated[int, Path(default=1)],
    status: Annotated[str, Query()],
) -> int:
    ...


@post("/api/v1/example", timeout=(1, 10))
async def post_example_2(
):
    ...

parse_func_options_test_cases = [
    ParseFuncOptionsTestCase(
        name="get_example_1",
        func=get_example_1,
        expected=RequestSpec(
            func_option=FunctionOption(method="get", path="/api/v1/example/{example_id}"),
            path_options={"example_id": Path(default=1)},
            query_options={"status": Query()},
            response_type=int,
        ),
    ),
    ParseFuncOptionsTestCase(
        name="post_example_2",
        func=post_example_2,
        expected=RequestSpec(
            func_option=FunctionOption(method="post", path="/api/v1/example", timeout=(1, 10)),
            response_type=None,
        ),
    ),
]


@pytest.mark.parametrize("test_case", parse_func_options_test_cases)
def test_parse_func_options(test_case: ParseFuncOptionsTestCase):
    result = parse_func_options(test_case.func, test_case.expected.func_option)
    assert result == test_case.expected
