#!/usr/bin/env python3

from plibsqlite import Database, table, C
import logging
import sys

if (len(sys.argv) > 1) and (sys.argv[1].lower() == "debug"):
    logging.basicConfig(level=logging.DEBUG)
    logging.getLogger("plibsqlite").setLevel(logging.DEBUG)


def print_select_statements(data) -> None:
    for d in data:
        print(d)
    return


db = Database("database.db")
table.use(db)


class User(table):
    user_id = table.Int(pk=True)
    username = table.Text(null=False)
    password = table.Text(null=False)


class UserBackup(table):
    user_id = table.Int(pk=True)
    username = table.Text(null=False)
    password = table.Text(null=False)


if __name__ == "__main__":
    User.create()
    UserBackup.create()

    values = {
        "pecific007": "mypassword",
        "jane_doe": "hunter2",
        "john_smith": "p@ssw0rd123",
        "alice99": "letmein456",
        "bob_the_builder": "canwefixit1",
        "charlie_dev": "qwerty789",
        "dana_admin": "securepass1",
        "eve_tester": "testpass2024",
        "frank_ops": "opspass99",
        "grace_qa": "qapassword5",
    }
    for k, v in values.items():
        User.query().insert(username=k, password=v).exec()

    data = User.query().select("*").exec()
    print_select_statements(data.fetchall())

    data_q = User.query().select("*")
    UserBackup.query().insert(data_q).exec()
    data = UserBackup.query().select("*").limit(5).exec()
    print_select_statements(data.fetchall())

    data = (
        User.query()
        .select("username", "password")
        .where(C("username", "LIKE", "%_%") & C("password", "LIKE", "%@%"))
        .exec()
    )

    print_select_statements(data.fetchall())

    User.destroy()
    UserBackup.destroy()

db.close()
