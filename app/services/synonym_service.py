from typing import List
from sqlmodel import Session, select
from app.db.database import engine
from app.models.synonym import Synonym

_synonym_cache: List[Synonym] = []  # in-memory cache for synonyms

def get_every_synonyms() -> List[Synonym]:
    """
    Retrieve all synonyms from cache if available; otherwise, fetch from DB.
    """
    global _synonym_cache
    if _synonym_cache:  # return cached data if present
        return _synonym_cache

    with Session(engine) as session:  # open DB session
        statement = select(Synonym)  # select all synonym records
        _synonym_cache = session.exec(statement).all()  # store results in cache

    return _synonym_cache
