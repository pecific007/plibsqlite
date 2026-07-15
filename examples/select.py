from tables import User
from plibsqlite import C
from helper import setup, debug, fill_table_user

debug()


def select_all():
    print("\nSelect all")
    rows = User.query().select("*").exec()
    print(rows.fetchall(), "\n")


def select_name_alice():
    print("\nSelect * with where: Alice")
    rows = User.query().select("*").where(C("username", "=", "alice")).exec()
    print(rows.fetchall(), "\n")


def select_email_like_me_and_id_2():
    print("\nSelect * with where: email='%.me' and id >= 2")
    rows = (
        User.query()
        .select("*")
        .where(C("email", "LIKE", "%.me") & C("id", ">=", 2))
        .exec()
    )
    print(rows.fetchall(), "\n")


def select_email_like_com_email_like_yahoo():
    print("\nSelect * with where: email='%.com' or email='%yahoo%'")
    rows = (
        User.query()
        .select("*")
        .where(C("email", "LIKE", "%+%") | C("email", "LIKE", "%yahoo%"))
        .exec()
    )
    print(rows.fetchall(), "\n")


def select_group_by_id():
    print("\nSelect id and username with group by: id")
    rows = User.query().select("id", "username").group_by("id").exec()
    print(rows.fetchall(), "\n")


def select_order_by_id_desc():
    print("\nSelect id and username with order by: id DESC")
    rows = User.query().select("id", "username").order_by({"id": "DESC"}).exec()
    print(rows.fetchall(), "\n")


def select_limit_2():
    print("\nSelect id and username with limit: 2")
    rows = User.query().select("id", "username").limit(2).exec()
    print(rows.fetchall(), "\n")


def select_table():
    select_all()
    select_name_alice()
    select_email_like_me_and_id_2()
    select_email_like_com_email_like_yahoo()
    select_group_by_id()
    select_order_by_id_desc()
    select_limit_2()


@setup
def main():
    fill_table_user()
    select_table()


if __name__ == "__main__":
    main()
