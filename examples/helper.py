# This is just a helper function for examples
# This module will be imported by the example files
from plibsqlite import Database, table, C
from tables import User, Post


def debug():
    import sys

    if len(sys.argv) > 1:
        if sys.argv[1].lower() == "debug":
            import logging

            logging.basicConfig(level=logging.DEBUG)


# This decoreator will help with setup
def setup(func):
    def wrapper():
        # Connect to in-memory database
        db = Database(":memory:")
        # Set table class's database as `db`
        table.use(db)
        # Create a table
        User.create()
        # Call the function
        func()
        # Drop the table
        User.destroy()
        # close connection with in-memory database
        db.close()

    return wrapper


def fill_table_user():
    print("\nFilling User table...")
    User.query().insert(username="alice", email="alice@gmail.com").exec()
    User.query().insert(username="bob", email="bob98@proton.me").exec()
    User.query().insert(username="charlie").exec()
    User.query().insert(username="david", email="dav1d@yahoo.com").exec()
    User.query().insert(username="ellen", email="ellen@gmail.com").exec()


def _user_id(username: str):
    user_id = (
        User.query()
        .select("id")
        .where(C("username", "=", username))
        .exec()
        .fetchone()[0]
    )
    return user_id


def fill_table_post():
    Post.query().insert(
        title="Hello", body="Hello World!", user_id=_user_id("alice")
    ).exec()
    Post.query().insert(
        title="First", body="Bob's first post", user_id=_user_id("bob")
    ).exec()
    Post.query().insert(
        title="Charlie post",
        body="",
        user_id=_user_id("charlie"),
    ).exec()
    Post.query().insert(
        title="Using sqlite3", body="It's great!", user_id=_user_id("ellen")
    ).exec()
    Post.query().insert(
        title="Python is good",
        body="This is very easy, too! Great for beginners and experts. (And c++ devs)",
        user_id=_user_id("ellen"),
    ).exec()
