from sqlalchemy import Column, Integer, String
# import database
from database import Base, engine


class Customer(Base):
    __tablename__ = "customers"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False)
    phone = Column(Integer, nullable=True)
    city = Column(String, nullable=True)


if __name__ == "__main__":
    models.Base.metadata.create_all(bind=engine)