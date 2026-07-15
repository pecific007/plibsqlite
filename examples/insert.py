from tables import User, UserBackup
from helper import setup, debug, fill_table_user

debug()


@setup
def main():
    print("Inserting users in User table")

    fill_table_user()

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
