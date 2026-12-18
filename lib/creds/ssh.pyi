from typing import List, Optional

from creds.users import User


class PublicKey:
    def __init__(self, raw: Optional[str], b64encoded: Optional[str]) -> None:
        self._raw = raw
        self._b64encoded = b64encoded

    @property
    def b64encoded(self) -> Optional[str]: ...

    @property
    def raw(self) -> Optional[str]: ...


def read_authorized_keys(username: str) -> List: ...


def write_authorized_keys(user: User, expected_keys: Optional[List] = None) -> List: ...
