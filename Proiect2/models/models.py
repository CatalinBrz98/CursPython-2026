from sqlalchemy import Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, Mapped, mapped_column, relationship
from db import engine

Base = declarative_base()

class UserModel(Base):
    __tablename__ = 'user'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(String(20), nullable=False, unique=True)
    password: Mapped[str] = mapped_column(String(64), nullable=False)

    def __str__(self):
        return f"User({self.id}, {self.username})"

    def __repr__(self):
        return self.__str__()


Base.metadata.create_all(engine)