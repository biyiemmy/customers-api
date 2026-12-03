from database import Base, engine
from models import Customer

Base.metadata.create_all(bind=engine)

print("Customers table created successfully!")
