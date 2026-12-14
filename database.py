import os
import re
import sqlite3
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent
DEFAULT_DATABASE_PATH = PROJECT_ROOT / "data" / "northstar.sqlite3"
SCHEMA_PATH = PROJECT_ROOT / "schema.sql"
EMAIL_PATTERN = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def get_database_path() -> Path:
    """Return the configured SQLite database path, defaulting to project data/."""
    return Path(os.environ.get("DATABASE_PATH", str(DEFAULT_DATABASE_PATH)))


def initialize_database() -> None:
    """Create the database directory and apply the idempotent SQL schema."""
    database_path = get_database_path()
    database_path.parent.mkdir(parents=True, exist_ok=True)
    schema = SCHEMA_PATH.read_text(encoding="utf-8")

    with sqlite3.connect(database_path) as connection:
        connection.executescript(schema)


def save_contact_message(name: str, email: str, message: str) -> None:
    """Validate and persist one contact message using parameterized SQL."""
    name = name.strip()
    email = email.strip()
    message = message.strip()

    if not name or len(name) > 100:
        raise ValueError("Please enter a name of 1–100 characters.")
    if len(email) > 254 or not EMAIL_PATTERN.fullmatch(email):
        raise ValueError("Please enter a valid email address.")
    if not message or len(message) > 5000:
        raise ValueError("Please enter a message of 1–5000 characters.")

    database_path = get_database_path()
    database_path.parent.mkdir(parents=True, exist_ok=True)

    with sqlite3.connect(database_path) as connection:
        connection.execute(
            """
            INSERT INTO contact_messages (name, email, message)
            VALUES (?, ?, ?)
            """,
            (name, email, message),
        )
