from plibsqlite import C
from tables import User
from helper import setup, debug, fill_table_user

debug()


def update_alice_email():
    row = (
        User.query()
        .select("username", "email")
        .where(C("username", "=", "alice"))
        .exec()
    )
    print("Alice before update:", row.fetchall())
    User.query().update(email="al@ice.com").where(C("username", "=", "alice")).exec()
    row = (
        User.query()
        .select("username", "email")
        .where(C("username", "=", "alice"))
        .exec()
    )
    print("Alice after update:", row.fetchall())


def update_bob_username():
    row = (
        User.query().select("username", "email").where(C("username", "=", "bob")).exec()
    )
    print("Bob before update:", row.fetchall())
    User.query().update(username="80b").where(C("username", "=", "bob")).exec()
    row = (
        User.query().select("username", "email").where(C("username", "=", "80b")).exec()
    )
    print("Bob after update:", row.fetchall())


def update_table():
    update_alice_email()
    update_bob_username()


@setup
def main():
    fill_table_user()
    update_table()


if __name__ == "__main__":
    main()
