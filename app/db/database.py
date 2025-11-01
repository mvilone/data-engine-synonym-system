from sqlmodel import create_engine
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Retrieve variables
DB_SERVER = os.getenv("DB_SERVER")
DB_DATABASE = os.getenv("DB_DATABASE")
DB_DRIVER = os.getenv("DB_DRIVER", "ODBC Driver 17 for SQL Server")  # default to 17 if not set
DB_TRUST_CERT = os.getenv("DB_TRUST_SERVER_CERT", "yes")

# Build connection string
connection_string = (
    f"mssql+pyodbc://@{DB_SERVER}/{DB_DATABASE}"
    f"?driver={DB_DRIVER.replace(' ', '+')}&trusted_connection={DB_TRUST_CERT}"
)

# Create SQLModel engine
engine = create_engine(connection_string, echo=True)
