from plibsqlite import table, Database
import sys

if len(sys.argv) > 1:
    if sys.argv[1].lower() == "debug":
        import logging

        logging.basicConfig(level=logging.DEBUG)


# make a table
class User(table):
    id = table.Int(pk=True)
    username = table.Text(null=False, unique=True)
    email = table.Text()


class UserBackup(table):
    id = table.Int(pk=True)
    username = table.Text(null=False, unique=True)
    email = table.Text()


class Post(table):
    id = table.Int(pk=True)
    title = table.Text(null=False, unique=True)
    body = table.Text()
    user_id = table.ForeignKey(User)


def main():
    # Connect to in-memory database
    db = Database(":memory:")
    # Set table class's database as `db`
    table.use(db)
    print("Creating table: User")
    # creating the table
    User.create()
    # dropping the table
    print("Deleting table: User")
    User.destroy()

    print("Creating table: UserBackup")
    UserBackup.create()
    print("Deleting table: UserBackup")
    UserBackup.destroy()
    print("Creating table: Post")
    Post.create()
    print("Deleting table: Post")
    Post.destroy()

    # close connection with in-memory database
    db.close()


if __name__ == "__main__":
    main()
