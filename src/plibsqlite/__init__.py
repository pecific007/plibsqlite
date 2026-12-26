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


class Table:
    @classmethod
    def use(cls, name: str, **kwargs) -> None:
        cls._db = Database(name, **kwargs)
        return None

    @classmethod
    def table(cls) -> None:
        if not cls._db:
            raise sqlite3.DatabaseError(
                "use `Table.use('mydb')` to connect to the database"
            )
        _name = cls.__name__.lower()
        part = ["CREATE TABLE IF NOT EXISTS", _name, "("]
        cols = cls.__dict__
        for k, v in cols.items():
            if isinstance(v, Col):
                part.append(v.to_sql(k))
                part.append(",")
        part.pop()
        part.append(")")
        stmt = " ".join(part)
        print(stmt)
        cls._db._con.execute(stmt)
        cls._db._con.commit()
        logger.info("Created Table: %s", _name)

    @classmethod
    def drop(cls) -> None:
        if not cls._db:
            raise sqlite3.DatabaseError(
                "use `Table.use('mydb') to connect to the database"
            )
        stmt = f"DROP TABLE IF EXISTS {cls.__name__}"
        cls._db._con.execute(stmt)
        cls._db._con.commit()
        return None
