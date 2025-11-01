from sqlmodel import SQLModel
from app.db.database import engine
from app.models.synonym import Synonym

# Create the table if it doesn't exist
SQLModel.metadata.create_all(engine)

# Confirm table creation
print("Synonym table created successfully")
