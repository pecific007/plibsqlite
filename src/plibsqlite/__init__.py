from enum import Enum
import sqlite3
import logging
from typing import Self, Any

# ----------------------------------------------------------------- #
# ----------- https://www.asciiart.eu/text-to-ascii-art ----------- #
# ----------------------------------------------------------------- #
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

    def __exit__(self, *_) -> None:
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


class Statement(Enum):
    CREATE = "CREATE"
    DELETE = "DELETE"
    UPDATE = "UPDATE"
    SELECT = "SELECT"
    INSERT = "INSERT"


class Query:
    """
    This class is responsible for building the statement.
    It's instances implicitly are created.
    The methods for statements (INSERT, SELECT, UPDATE, etc.) are implicitly called by similar methods in the `Table` class
    """

    def __init__(self, table: type, db: Database) -> None:
        self.table = table
        self.stmt = ""
        self.params = []
        self.db = db
        return

    def validate(self) -> bool:
        # More stuff TBD
        return False

    def run(self) -> sqlite3.Cursor:
        """
        This method runs the built statement and commits immediately
        Ex:
        User.select("*").run()
        User.insert(name="Pecific007", password="abc").run()
        """
        if not self.stmt:
            raise sqlite3.ProgrammingError("Statement cannot be empty")
        cur = self.db._con.execute(self.stmt, self.params)
        logger.info("Executed: %s, params: %s", self.stmt, self.params)
        self.db._con.commit()
        return cur

    def dict(self) -> list[dict[str, Any]]:
        """
        This method returns python a list of python dictionaries that contains the column name as the key and the record as the value.
        That can easily be turned into json using python's json module.
        """
        self.db._con.row_factory = sqlite3.Row
        cur = self.run().fetchall()
        jd = [dict(row) for row in cur]
        self.db._con.row_factory = None
        return jd

    def raw(self, stmt: str, params: list[Any] = []) -> sqlite3.Cursor:
        if not stmt:
            raise sqlite3.ProgrammingError("Statement cannot be empty")
        cur = self.db._con.execute(stmt, params)
        logger.info("Executed: %s, params: %s", stmt, params)
        self.db._con.commit()
        return cur

    def select(self, what: tuple[str, ...]) -> Self:
        self.s_type = Statement.SELECT
        parts = [self.s_type.name, ", ".join(what), "FROM", self.table.__name__.lower()]
        self.stmt = " ".join(parts)
        logger.info("Select statement: %s", self.stmt)
        return self

    def insert(self, **kwargs: Any) -> Self:
        if not kwargs:
            raise sqlite3.ProgrammingError("No data passed to the function to insert")
        self.s_type = Statement.INSERT
        parts = [self.s_type.name, "INTO", self.table.__name__.lower()]
        keys = []
        vals = []
        for k, v in kwargs.items():
            if k not in self.table.__dict__.keys():
                raise sqlite3.ProgrammingError("Invalid column name")
            keys.append(k)
            if isinstance(v, str):
                vals.append(f"'{v}'")
            else:
                vals.append(v)
        keys = "(" + ", ".join(keys) + ")"
        vals = "VALUES(" + ", ".join(vals) + ")"
        parts.append(keys)
        parts.append(vals)

        self.stmt = " ".join(parts)

        logger.info("Insert statement: %s", self.stmt)
        return self


class Table:
    """
    This class is the main class that user will be interacting with.
    It is inherited by a class that defines the schema for a table.
    The user can connect with the database and perform statements on the database using the methods provided by this class.
    Ex:
    ```python
    class User(Table):
        id = Col.Int(pk=True)
        name = Col.Text(unique=True, null=False)
        password = Col.Text(null=True)
    ```
    """

    @classmethod
    def use(cls, db: str | Database, **kwargs) -> None:
        """
        This method will connect to the database
        You only need to set this once during the program.
        Either provide the name of the database or create a `Database` object and pass that in as `db`.
        Ex:
        ```python
        Table.use("data.db")
        Table.use(Database(":memory:"))
        ```
        """
        if isinstance(db, Database):
            cls._db = db
        else:
            cls._db = Database(db, **kwargs)
        return

    @classmethod
    def table(cls) -> None:
        """
        This method is used to create a table.
        It will create a table only if it doesn't already exist.
        """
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
        """
        This method is used to `DROP` a table.
        Be careful with using destructive methods like drop, update, alter and delete.
        """
        if not cls._db:
            raise sqlite3.DatabaseError(
                "use `Table.use('mydb') to connect to the database"
            )
        stmt = f"DROP TABLE IF EXISTS {cls.__name__}"
        cls._db._con.execute(stmt)
        cls._db._con.commit()
        return None

    @classmethod
    def select(cls, *args: str) -> Query:
        """
        This method is used to create `SELECT` statements
        Ex:
        ```python
        User.select("*")                 == "SELECT * FROM user"
        User.select("id", "name", "age") == "SELECT id, name, age FROM user"
        ```
        """
        return Query(cls, cls._db).select(args)

    @classmethod
    def insert(cls, **kwargs: Any) -> Query:
        """
        This method is used to create `INSERT` statements
        Ex:
        ```python
        User.insert(name="Pecific007", age=100) == "INSERT INTO user(name, age) VALUES('Pecific007', 100)"
        ```
        """
        return Query(cls, cls._db).insert(**kwargs)

    @classmethod
    def raw(cls, stmt: str, params: list[Any] = []) -> sqlite3.Cursor:
        """
        This method is used to run raw queries on the table.
        Pass the statement as the first argument and the parameters (if needed) as the second argument
        Ex:
        ```python
        User.raw("SELECT * FROM user")
        User.raw("DELETE FROM user WHERE name = ?", ["Pecific007"])
        ```
        """
        return Query(cls, cls._db).raw(stmt, params)
