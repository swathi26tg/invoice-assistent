from database import Base, engine
import models  # this import registers the tables

Base.metadata.create_all(bind=engine)
print("Tables created!")