import sqlite3
import hashlib


DATABASE = "chat.db"


def hash_password(password):
    """Convert a password into a SHA-256 hash."""
    return hashlib.sha256(password.encode()).hexdigest()


def register(username, password):
    """Register a new user."""

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    hashed_password = hash_password(password)

    try:
        cursor.execute(
            "INSERT INTO users (username, password) VALUES (?, ?)",
            (username, hashed_password)
        )

        connection.commit()
        print("Registration successful!")

    except sqlite3.IntegrityError:
        print("Username already exists.")

    finally:
        connection.close()


def login(username, password):
    """Check if username and password are correct."""

    connection = sqlite3.connect(DATABASE)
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

if __name__ == "__main__":

    while True:

        print("\n1. Register")
        print("2. Login")
        print("3. Exit")

        choice = input("Choose: ")

        if choice == "1":
            username = input("Username: ")
            password = input("Password: ")
            register(username, password)

        elif choice == "2":
            username = input("Username: ")
            password = input("Password: ")
            login(username, password)

        elif choice == "3":
            break