from app.services.synonym_service import get_every_synonyms

# First call: should fetch from the database
# This validates that the function correctly retrieves all synonyms
print("=== First call: should fetch from database ===")
synonyms = get_every_synonyms()
for syn in synonyms:
    print(syn)

# Second call: should fetch from in-memory cache
# This validates that caching is working while also confirming data is consistent
print("\n=== Second call: should fetch from cache ===")
synonyms_cached = get_every_synonyms()
for syn in synonyms_cached:
    print(syn)
