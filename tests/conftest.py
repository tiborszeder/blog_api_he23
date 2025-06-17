from fastapi.testclient import TestClient
from pytest import fixture
from sqlmodel import SQLModel, Session, create_engine
from app.main import app
from app.database import get_session
from app.models.user import User
from app.models.post import Post

@fixture
def db():
    sqlite_file_name = "database_test.db"
    sqlite_url = f"sqlite:///{sqlite_file_name}"

    connect_args = {"check_same_thread": False}
    engine = create_engine(sqlite_url, connect_args=connect_args)

    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)

    def overrite_get_session():
        with Session(engine) as session:
            yield session

    app.dependency_overrides[get_session] = overrite_get_session

    return Session(engine)

@fixture
def client(db):
    return TestClient(app)

@fixture
def user_homer(db):
    homer = User()
    homer.email = "homer@simpsons.com"
    homer.password = "doughnut"

    db.add(homer)
    db.commit()
    db.refresh(homer)

    return homer

@fixture
def first_post(db, user_homer):
    post = Post()
    post.title = "First Post"
    post.content = "This is the content of the first post."
    post.user_id = user_homer.id

    db.add(post)
    db.commit()
    db.refresh(post)

    return post