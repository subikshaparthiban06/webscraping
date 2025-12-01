from sqlalchemy import Column, Integer, String, Float, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL = "sqlite:///../imdb.db"

Base = declarative_base()
engine = create_engine(DATABASE_URL, echo=False)
SessionLocal = sessionmaker(bind=engine)


class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True)
    title = Column(String)
    year = Column(Integer)
    rating = Column(Float)
    imdb_url = Column(String)
    poster_url = Column(String)


# Run this file once to create tables
if __name__ == "__main__":
    Base.metadata.create_all(engine)
    print("Database & tables created successfully.")
