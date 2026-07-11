# Plibsqlite

- Plibsqlite is a wrapper of a subset of python's sqlite3 library.
- This can perform basic C.U.R.D with some convenient functions.
- It is possible to make some advance statements.
- I made this to use this on my small scale projects.
- It can complete CS50's SQLite problemsets.

## Example

Here is a quick example of how to use this library. The usage of all the functions is shown in the [`examples.py`](./examples.py)

``` python
from plibsqlite import Database, col, DataType

db = Database("database.db")
db.create_table("users", columns = [
    col("id", DataType.INTEGER, pk=True, null=False),
    col("username", DataType.TEXT, null=False),
    col("is_active", DataType.BOOL, null=False),
])
db.insert("users", username="first", is_active=True).exec()
db.insert("users", username="second", is_active=False).exec()
users = db.select("*", "users").where("=", {"is_active": True}).exec()
print(users.fetchall())
```
> Output:
> ```
> [(1, 'first', 1)]
> ```
