from declhttp import Client, get, Path, Query
import inspect
from typing import Annotated, get_type_hints

@get("/devices/{device_id}")
async def get_device(
    self,
    status: Annotated[str, Query(default="active")],
    device_id: int = Path(default=1),
) -> int:
    ...


@get("/devices/{device_id}", timeout=(1, 10))
async def get_device2(
    self,
    device_id: Annotated[int, Path()],
    status: Annotated[str, Query()]
):
    ...

if __name__ == "__main__":

    # print(get_type_hints(get_device, include_extras=True))
    # print(inspect.signature(get_device))
    sign = inspect.signature(get_device)
    # print(sign.return_annotation)
    for name, param in sign.parameters.items():
        print(param.name, param.annotation, param.default)

    # print(get_type_hints(get_device2, include_extras=True))
    # print(inspect.signature(get_device2))