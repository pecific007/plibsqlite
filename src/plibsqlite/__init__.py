import sqlite3
import logging
from typing import Self, Any

# ------------------------------------------------------------------#
#  88""Yb 88     88 88""Yb .dP"Y8  dP"Yb  88     88 888888 888888   #
#  88__dP 88     88 88__dP `Ybo." dP   Yb 88     88   88   88__     #
#  88"""  88  .o 88 88""Yb o.`Y8b Yb b dP 88  .o 88   88   88""     #
#  88     88ood8 88 88oodP 8bodP'  `"YoYo 88ood8 88   88   888888   #
# ------------------------------------------------------------------#


logger = logging.getLogger(__name__)


class Database:
    _con: sqlite3.Connection

    def __init__(self, path: str, **kwargs) -> None:
        self._con = sqlite3.connect(path, **kwargs)
        logger.info("Connected to db: %s", path)
        self._con.execute("PRAGMA foreign_keys = ON")
        logger.info("Turned on Foreign keys")

    def close(self) -> None:
        self._con.close()

    def __enter__(self) -> Self:
        return self

    def __exit__(self) -> None:
        self.close()
        return


class Col:
    def __init__(
        self,
        type: str,
        pk: bool = False,
        null: bool = True,
        ai: bool = False,
        unique: bool = False,
        default: Any = None,
    ) -> None:
        self.type = type
        self.pk = pk
        self.null = null
        self.ai = ai
        self.unique = unique
        self.default = default

    def to_sql(self, name: str) -> str:
        self.name = name
        col = [name, self.type]
        if self.pk:
            col.append("PRIMARY KEY")
        if not self.null:
            col.append("NOT NULL")
        if self.ai:
            col.append("AUTOINCREMENT")
        if self.unique:
            col.append("UNIQUE")
        if self.default is not None:
            if isinstance(self.default, str):
                # adding single quotes around the string
                col.append(f"DEFAULT '{self.default}'")
            else:
                col.append(f"DEFAULT {self.default}")
        return " ".join(col)

    Blob = lambda **kw: Col("BLOB", **kw)  # noqa: E731 -- to shutup Ruff lsp
    Bool = lambda **kw: Col("BOOLEAN", **kw)  # noqa: E731
    Float = lambda **kw: Col("REAL", **kw)  # noqa: E731
    Int = lambda **kw: Col("INTEGER", **kw)  # noqa: E731
    Json = lambda **kw: Col("JSON", **kw)  # noqa: E731
    Text = lambda **kw: Col("TEXT", **kw)  # noqa: E731
    Numeric = lambda **kw: Col("NUMERIC", **kw)  # noqa: E731
