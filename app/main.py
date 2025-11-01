from fastapi import FastAPI
from app.services.synonym_service import get_every_synonyms

app = FastAPI(title="Data Engine Synonym API")  # create FastAPI app

@app.get("/synonyms")
def read_synonyms():
    """
    Endpoint to retrieve all synonyms.
    """
    synonyms = get_every_synonyms()  # fetch synonyms from service (cache or DB)
    return [s.dict() for s in synonyms]  # convert SQLModel objects to JSON
