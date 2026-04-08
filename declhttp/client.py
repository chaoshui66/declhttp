from aiohttp import ClientSession

__all__ = ["Client"]


class Client:

    def __init__(self, base_url: str, session: ClientSession | None = None):
        self._self_session_flag = False
        if session is None:
            session = ClientSession()
            self._self_session_flag = True
        self.base_url = base_url
        self.session = session

    async def __aenter__(self):
        return self

    async def __aexit__(self, exc_type, exc_value, traceback):
        if self._self_session_flag and not self.session.closed:
            await self.session.close()
