from tables import User
from plibsqlite import C
from helper import setup, fill_table_user


def delete_people():
    print("Deleting alice")
    User.query().delete().where(C("username", "=", "alice")).exec()

    print("Deleting bob")
    User.query().delete().where(C("username", "=", "bob")).exec()

    print("Deleting charlie")
    User.query().delete().where(C("username", "=", "charlie")).exec()

    print("Deleting david")
    User.query().delete().where(C("username", "=", "david")).exec()


@setup
def main():
    fill_table_user()
    row = User.query().select("*").exec()
    print("\nBefore deleting:")
    print(row.fetchall())
    row = User.query().select("*").exec()
    print("\nAfter deleting:")
    print(row.fetchall())


if __name__ == "__main__":
    main()
