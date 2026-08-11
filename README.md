# Plibsqlite

[![CI](https://github.com/pecific007/plibsqlite/actions/workflows/test.yaml/badge.svg)](https://github.com/pecific007/plibsqlite/actions/workflows/test.yaml)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

- Plibsqlite is a simple [ORM](https://en.wikipedia.org/wiki/Object%E2%80%93relational_mapping) (Object Relational Mapping) style API for SQLite
- It is a wrapper of python's sqlite3 library
- This can perform basic C.U.R.D with some convenient API.
- It is possible to make some advance statements.
- I made this to use this on my small scale projects.
- A lot of it's design is inspired by [Django](https://github.com/django/django)'s ORM.

> [!CAUTION]
> Plibsqlie is vulnerable to sql injection as of now.  
> I am currently working to rememdy that.  
> (Getting SQL injected in 2026 🥀)

## Example

``` python
# users.py
from plibsqlite import Database, table, C

# Connect to the database
db = Database("database.db")
table.use(db)

# Define the table
class User(table):
    id = table.Int(pk=True)
    username = table.Text(null=False, unique=True)
    password = table.Text(null=False)
    is_active = table.Bool()

# Create the table
User.create()

# Insert values into the table
User.query().insert(username="First", password="FirstPassword", is_active=True).exec()
User.query().insert(username="Second", password="SecondPassword", is_active=False).exec()

# Select values from table
table_data = User.query().select("*").where(C("is_active", "=", True)).exec().fetchall()

print(table_data)

# Drop the table
User.destroy()
```

> Output:
> ```
> $ uv run users.py
> [(1, 'First', 'FirstPassword', 1)]
> ```

### Order:
Since the the query builder is just a string concactinator, the order in which the methods are called matters. Below is a simple map of order:
```
select -> join -> where -> group_by -> having -> order_by -> limit
```

### Demo:
A demo for plibsqlite: [Phonebook](https://github.com/pecific007/phonebook)
