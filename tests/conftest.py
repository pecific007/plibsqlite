import pytest
from plibsqlite import Database, table
import plibsqlite

print("PLIBSQLITE LOADED FROM:", plibsqlite.__file__)

# --- Define tables ---


class User(table):
    id = table.Int(pk=True, ai=True)
    username = table.Text(null=False, unique=True)
    password = table.Text(null=False)
    is_active = table.Bool(default=1)


class Post(table):
    id = table.Int(pk=True, ai=True)
    title = table.Text(null=False)
    body = table.Text(null=True)
    user_id = table.ForeignKey(User, "id")


@pytest.fixture
def db():
    """Fresh in-memory database + tables for each test."""
    database = Database(":memory:")
    table.use(database)
    User.create()
    Post.create()
    yield database
    Post.destroy()
    User.destroy()
    database.close()


@pytest.fixture
def UserModel():
    return User


@pytest.fixture
def PostModel():
    return Post
