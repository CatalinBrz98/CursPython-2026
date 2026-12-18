from sqlalchemy import create_engine, Integer, String, text, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Mapped, mapped_column

Base = declarative_base()

class UserModel(Base):
    __tablename__ = 'user'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(String(50), nullable=False, unique=True)
    email: Mapped[str] = mapped_column(String(100), nullable=False, unique=True)
    password: Mapped[str] = mapped_column(String(300), nullable=False)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50))
    age: Mapped[int] = mapped_column(Integer)

    def __str__(self):
        return f"User({self.id}, {self.username}, {self.email})"

    def __repr__(self):
        return self.__str__()

# nume,categorie,pret,reducere,stoc

class ProductModel(Base):
    __tablename__ = 'product'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50), nullable=False)
    category: Mapped[str] = mapped_column(String(50))
    price: Mapped[float] = mapped_column(Float, nullable=False)
    discount: Mapped[float] = mapped_column(Float, default=0)
    stock: Mapped[int] = mapped_column(Integer, default=0)

    def __str__(self):
        return f"User({self.id}, {self.name}, {self.price})"

    def __repr__(self):
        return self.__str__()

engine = create_engine('mysql+pymysql://root:xX5eCIaToWMYd9vUbY2o7roW@localhost:3306/shop')
Base.metadata.create_all(engine)


SessionMaker = sessionmaker(engine)
session = SessionMaker()


# new_user = UserModel(name="Nou user", age=12412)
# session.add(new_user)

# users = session.query(UserModel).all()
# for user in users:
#     print(user.name, user.age)
# print(users)

# existing_user = users[0]
# existing_user.age = 25
# existing_user.age += 1

# existing_user = users[-1]
# session.delete(existing_user)

# users_cursor = session.execute(text("SELECT * FROM user;"))
# print(users_cursor.all())

# session.commit()


# print(session.query(UserModel.id, UserModel.name, UserModel.id).filter(UserModel.age == 27).all())