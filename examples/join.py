from plibsqlite import C, Col
from tables import User, Post
from helper import setup, debug, fill_table_user, fill_table_post

debug()


def join_user_and_post():
    row = (
        User.query()
        .select("username", "title")
        .join(Post, C("User.id", "=", Col("Post.user_id")))
        .exec()
    )
    print(row.fetchall())


def join_user_post_outer():
    row = (
        User.query()
        .select("username", "title")
        .join(Post, C("User.id", "=", Col("Post.user_id")), "LEFT")
        .exec()
    )
    print(row.fetchall())


@setup
def main():
    print("Created Post table.")
    Post.create()
    fill_table_user()
    fill_table_post()

    print("\nINNER JOIN User and Post tables.")
    join_user_and_post()
    print("\nLEFT JOIN User and Post tables.")
    join_user_post_outer()

    print("Dropped Post table.")
    Post.destroy()


if __name__ == "__main__":
    main()
