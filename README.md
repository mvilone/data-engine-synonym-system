# Data Engine Synonym System

## Overview

The Data Engine Synonym System provides efficient access to synonym information from a SQL Server database. It features in-memory caching for faster retrieval and exposes a FastAPI endpoint `/synonyms` for bulk retrieval of all synonym records.

## Setup

1. **Create a virtual environment:**

   ```bash
   python -m venv venv
   ```
2. **Activate the virtual environment:**

   ```bash
   # Windows
   venv\Scripts\activate
   ```
3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```
4. **Configure database connection:**
   Create a `.env` file in the project root with your SQL Server connection details.

## Implementation Steps

1. **Environment & Packages:**

   * Created a virtual environment.
   * Installed `sqlmodel`, `pyodbc`, and `python-dotenv`.

2. **Database Connection:**

   * Created `database.py` to manage the SQL Server connection.
   * Used environment variables to securely store credentials.

3. **Test Database Connection:**

   * Verified DB connection works by executing a simple query.

4. **Synonym Model:**

   * Defined the `Synonym` table using SQLModel with fields: `id`, `word`, and `synonyms`.

5. **Data Retrieval:**

   * Implemented `get_every_synonyms()` to fetch all synonym records from the database.

6. **Caching:**

   * Added in-memory caching to reduce repeated database queries.
   * Cache stores data after the first call and is used in subsequent calls.

7. **API Endpoint:**

   * Created `/synonyms` endpoint in FastAPI.
   * Endpoint returns JSON-formatted synonym data, leveraging the caching layer.

8. **Optional Enhancements:**

   * Redis-based caching or TTL expiration could be added.
   * In-memory caching satisfies the main functional requirements.

9. **Testing:**

   * Verified database table creation and data retrieval.
   * Tested caching mechanism and API endpoint functionality.

## Testing Instructions

1. **Create the database table:**

   ```bash
   python -m app.db.create_tables
   ```

   This ensures the `Synonym` table exists in the database.

2. **Test data retrieval and caching:**

   ```bash
   python -m tests.test_connection
   ```

   Demonstrates fetching data from the database on the first call and using the cache on subsequent calls.

3. **Test the API endpoint:**

   ```bash
   python -m pytest tests/test_api.py
   ```

   Confirms that the `/synonyms` endpoint returns the correct JSON data.

## Notes

* All core functional requirements are implemented.
* The system efficiently retrieves synonym data and leverages caching to optimize performance.
* Optional caching strategies (like Redis) are not required for assessment completion.
