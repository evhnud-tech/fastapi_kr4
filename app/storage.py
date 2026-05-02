from __future__ import annotations

from itertools import count
from threading import Lock
from typing import Any

users_db: dict[int, dict[str, Any]] = {}
_user_id_seq = count(start=1)
_user_id_lock = Lock()


def next_user_id() -> int:
    with _user_id_lock:
        return next(_user_id_seq)


def reset_user_storage() -> None:
    global _user_id_seq
    with _user_id_lock:
        users_db.clear()
        _user_id_seq = count(start=1)
