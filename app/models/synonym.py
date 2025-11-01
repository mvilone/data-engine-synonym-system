from sqlmodel import SQLModel, Field

class Synonym(SQLModel, table=True):
    """
    Represents a synonym record in the database.
    Each record has a unique ID, the word itself, and its associated synonyms.
    """
    __tablename__ = "Synonym"       # exact table name
    __table_args__ = {"schema": "dbo"}  # schema name

    id: int = Field(default=None, primary_key=True)  # primary key
    word: str  # the word itself
    synonyms: str  # associated synonyms

    def __str__(self):
        return f"id: {self.id}, word: {self.word}, synonyms: {self.synonyms}"
