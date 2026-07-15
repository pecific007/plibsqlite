from tables import User, UserBackup
from helper import setup, debug

debug()


@setup
def main():
    print("Inserting users in User table")
    User.query().insert(username="alice", email="alice@gmail.com").exec()
    User.query().insert(username="bob", email="bob98@proton.me").exec()
    User.query().insert(username="charlie").exec()
    User.query().insert(username="david", email="dav1d@yahoo.com").exec()
    User.query().insert(username="ellen", email="ellen@gmail.com").exec()

    rows = User.query().select("*").exec()
    print("User table:", rows.fetchall(), "\n")

    UserBackup.create()

    print("Copying User table into UserBackup, by passing a query.")
    UserBackup.query().insert(User.query().select("*")).exec()
    rows = UserBackup.query().select("*").exec()
    print("UserBackup table:", rows.fetchall(), "\n")

    UserBackup.destroy()


if __name__ == "__main__":
    main()
