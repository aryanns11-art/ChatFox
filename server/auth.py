import sqlite3
import hashlib
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "chat.db")


def hash_password(password):
    """Convert a password into a SHA-256 hash."""
    return hashlib.sha256(password.encode()).hexdigest()


def register(username, password):
    """Register a new user."""

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    hashed_password = hash_password(password)

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hashed_password)
        )

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


def login(username, password):
    """Check if username and password are correct."""

    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    hashed_password = hash_password(password)

    cursor.execute(
        "SELECT * FROM users WHERE username=? AND password=?",
        (username, hashed_password)
    )

    user = cursor.fetchone()

    connection.close()

    if user:
        print("Login successful!")
        return True

    print("Invalid username or password.")
    return False
