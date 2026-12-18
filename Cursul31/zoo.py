from sqlalchemy import create_engine, Integer, String, TIMESTAMP, ForeignKey
from sqlalchemy.orm import declarative_base, sessionmaker, Mapped, mapped_column, relationship
from datetime import datetime

Base = declarative_base()

class SpeciesModel(Base):
    __tablename__ = 'species'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(64), nullable=False, unique=True)
    category: Mapped[str] = mapped_column(String(64), nullable=False)
    description: Mapped[str | None] = mapped_column(String(256), nullable=True)
    animals: Mapped[list["AnimalModel"]] = relationship("AnimalModel", back_populates="species")

    def __str__(self):
        return f"Species({self.id}, {self.name}, {self.category})"

    def __repr__(self):
        return self.__str__()

class AnimalModel(Base):
    __tablename__ = 'animal'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(64), nullable=False)
    birthday: Mapped[datetime] = mapped_column(TIMESTAMP, nullable=False)
    species_id: Mapped[int] = mapped_column(ForeignKey(SpeciesModel.id), nullable=False)
    species: Mapped["SpeciesModel"] = relationship("SpeciesModel", back_populates="animals")
    users: Mapped[list["UserModel"]] = relationship("UserModel", back_populates="animal")

    def __str__(self):
        return f"Animal({self.id}, {self.name}, {self.species.name})"

    def __repr__(self):
        return self.__str__()

class UserModel(Base):
    __tablename__ = 'user'
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    username: Mapped[str] = mapped_column(String(20), nullable=False, unique=True)
    email: Mapped[str] = mapped_column(String(64), nullable=True, unique=True)
    hashed_password: Mapped[str] = mapped_column(String(64), nullable=False)
    animal_id: Mapped[int | None] = mapped_column(ForeignKey(AnimalModel.id), nullable=True)
    animal: Mapped["AnimalModel"] = relationship("AnimalModel", back_populates="users")

    def __str__(self):
        if self.animal_id is None:
            return f"User({self.id}, {self.username})"
        else:
            return f"User({self.id}, {self.username}, {self.animal.name})"

    def __repr__(self):
        return self.__str__()


engine = create_engine('mysql+pymysql://root:xX5eCIaToWMYd9vUbY2o7roW@localhost:3306/zoo')
Base.metadata.create_all(engine)


SessionMaker = sessionmaker(engine)
session = SessionMaker()

def ex2():
    species = [
        {
            "name": "African Elephant",
            "category": "mammal",
            "description": "The largest living land animal, known for its large ears and trunk."
        },
        {
            "name": "Bengal Tiger",
            "category": "mammal",
            "description": "A large striped feline native to the Indian subcontinent."
        },
        {
            "name": "Blue Whale",
            "category": "mammal",
            "description": None
        },
        {
            "name": "Red Fox",
            "category": "mammal",
            "description": "An adaptable omnivore found across much of the Northern Hemisphere."
        },
        {
            "name": "Giant Panda",
            "category": "mammal",
            "description": "A bear native to China that primarily feeds on bamboo."
        },
        {
            "name": "Bald Eagle",
            "category": "bird",
            "description": "A large bird of prey and national symbol of the United States."
        },
        {
            "name": "Emperor Penguin",
            "category": "bird",
            "description": "The tallest and heaviest living penguin species."
        },
        {
            "name": "Common Ostrich",
            "category": "bird",
            "description": "The largest living bird, native to Africa."
        },
        {
            "name": "Peregrine Falcon",
            "category": "bird",
            "description": "A bird of prey famous for its exceptionally fast dives."
        },
        {
            "name": "Scarlet Macaw",
            "category": "bird",
            "description": "A colorful parrot native to Central and South American forests."
        },
        {
            "name": "Great White Shark",
            "category": "fish",
            "description": "A large predatory shark found in coastal and offshore waters."
        },
        {
            "name": "Clownfish",
            "category": "fish",
            "description": "A brightly colored reef fish that often lives among sea anemones."
        },
        {
            "name": "Atlantic Salmon",
            "category": "fish",
            "description": "A migratory fish that travels between freshwater and the ocean."
        },
        {
            "name": "Manta Ray",
            "category": "fish",
            "description": "A large, filter-feeding cartilaginous fish."
        },
        {
            "name": "Seahorse",
            "category": "fish",
            "description": "A small fish with an upright posture and a distinctive horse-like head."
        },
        {
            "name": "Komodo Dragon",
            "category": "reptile",
            "description": "The world's largest living lizard, native to Indonesian islands."
        },
        {
            "name": "Green Sea Turtle",
            "category": "reptile",
            "description": "A marine turtle found in tropical and subtropical oceans."
        },
        {
            "name": "King Cobra",
            "category": "reptile",
            "description": "A venomous snake native to forests across South and Southeast Asia."
        },
        {
            "name": "Nile Crocodile",
            "category": "reptile",
            "description": "A large crocodilian found throughout much of sub-Saharan Africa."
        },
        {
            "name": "Chameleon",
            "category": "reptile",
            "description": "A lizard known for its independently moving eyes and color-changing abilities."
        },
        {
            "name": "Red-Eyed Tree Frog",
            "category": "amphibian",
            "description": "A brightly colored frog native to Central American rainforests."
        },
        {
            "name": "Axolotl",
            "category": "amphibian",
            "description": "An aquatic salamander famous for retaining juvenile characteristics throughout adulthood."
        },
        {
            "name": "American Bullfrog",
            "category": "amphibian",
            "description": "A large frog native to North America."
        },
        {
            "name": "Fire Salamander",
            "category": "amphibian",
            "description": "A black salamander with distinctive yellow markings."
        },
        {
            "name": "Monarch Butterfly",
            "category": "insect",
            "description": "A butterfly famous for its long-distance seasonal migrations."
        },
        {
            "name": "Honey Bee",
            "category": "insect",
            "description": "A social insect that produces honey and pollinates flowering plants."
        },
        {
            "name": "Praying Mantis",
            "category": "insect",
            "description": "A predatory insect recognized by its folded front legs."
        },
        {
            "name": "Emperor Scorpion",
            "category": "arachnid",
            "description": "One of the largest scorpion species, native to West Africa."
        },
        {
            "name": "Goliath Birdeater",
            "category": "arachnid",
            "description": "A very large tarantula native to South American rainforests."
        },
        {
            "name": "Giant Pacific Octopus",
            "category": "mollusk",
            "description": "A highly intelligent marine invertebrate with eight arms."
        }
    ]
    for new_species_dict in species:
        new_species = SpeciesModel(
            name=new_species_dict["name"],
            category=new_species_dict["category"],
            description=new_species_dict["description"]
        )

        session.add(new_species)

    session.commit()

def ex3():
    species = session.query(SpeciesModel).all()
    for species_obj in species:
        print(species_obj)

def ex4():
    species = session.query(SpeciesModel).filter(SpeciesModel.category == "mammal").all()
    for species_obj in species:
        print(species_obj)

def ex5():
    # species = session.query(SpeciesModel).filter(SpeciesModel.description == None).first()
    # if species is not None:
    #     species.description = "The largest animal known to have ever existed."
    species = session.query(SpeciesModel).filter(SpeciesModel.description == None).all()
    for species_obj in species:
        description = input(f'What do you want to be the description of the animal "{species_obj.name}"? ')
        species_obj.description = description
    session.commit()

def ex6():
    session.query(SpeciesModel).filter(SpeciesModel.category == "fish").delete()
    session.commit()

def add_animals():
    penguin_species = session.query(SpeciesModel).filter(SpeciesModel.name == "Emperor Penguin").first()
    penguin = AnimalModel(name="Eugen", birthday=datetime(year=2000, month=6, day=10), species_id=penguin_species.id)
    session.add(penguin)

    fox_species = session.query(SpeciesModel).filter(SpeciesModel.name == "Red Fox").first()
    fox = AnimalModel(name="Igris", birthday=datetime(year=2005, month=1, day=10), species_id=fox_species.id)
    session.add(fox)

    session.commit()

def add_users():
    catalin = UserModel(username="catalin", email="catalin@yahoo.com", hashed_password="parola")
    alexandru = UserModel(username="alexandru", hashed_password="parola_mult_mai_sigura")
    silvia = UserModel(username="silvia", hashed_password="alta_parola_sigura")
    session.add_all([catalin, alexandru, silvia])

    session.commit()

def alex_adopt():
    alexandru = session.query(UserModel).filter(UserModel.username == "alexandru").first()
    eugen_pingu = session.query(AnimalModel).filter(AnimalModel.name == "Eugen").first()
    alexandru.animal_id = eugen_pingu.id

    session.commit()

def cata_adopt():
    catalin = session.query(UserModel).filter(UserModel.username == "catalin").first()
    eugen_pingu = session.query(AnimalModel).filter(AnimalModel.name == "Eugen").first()
    catalin.animal = eugen_pingu

    session.commit()

def silvia_adopt():
    silvia = session.query(UserModel).filter(UserModel.username == "silvia").first()
    igris_fox = session.query(AnimalModel).filter(AnimalModel.name == "Igris").first()
    silvia.animal = igris_fox

    session.commit()

if __name__ == "__main__":
    # ex6()
    # animals = session.query(AnimalModel).all()
    # for animal in animals:
    #     animal_species = session.get(SpeciesModel, animal.species_id)
    #     print(animal, animal_species)

    # animals = session.query(AnimalModel, SpeciesModel).join(SpeciesModel, AnimalModel.species_id == SpeciesModel.id).all()
    # for animal in animals:
    #     print(animal)

    users = session.query(UserModel, AnimalModel).join(AnimalModel, isouter=True).all()
    for user in users:
        print(user)

    # users = session.query(UserModel).all()
    # for user in users:
    #     print(user)

    # animals = session.query(AnimalModel).all()
    # for animal in animals:
    #     print(animal)
    #     print(animal.species)