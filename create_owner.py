

from getpass import getpass
from werkzeug.security import generate_password_hash
from db import get_db_connection
import mysql.connector


def create_owner():
    connection = None
    cursor = None

    try:
        connection = get_db_connection()
        cursor = connection.cursor(dictionary=True)

        cursor.execute(
            "SELECT user_id FROM users WHERE role = %s",
            ("OWNER",)
        )

        if cursor.fetchone():
            print("An Owner account already exists.")
            return

        name = input("Enter Owner name: ").strip()
        email = input("Enter Owner email: ").strip().lower()
        password = getpass("Enter password: ")
        confirm_password = getpass("Confirm password: ")

        if not name or not email or not password:
            print("All fields are required.")
            return

        if len(name) > 100 or len(email) > 150 or "@" not in email:
            print("Invalid name or email.")
            return

        if len(password) < 8:
            print("Password must contain at least 8 characters.")
            return

        if password != confirm_password:
            print("Passwords do not match.")
            return

        password_hash = generate_password_hash(password)

        cursor.execute(
            """
            INSERT INTO users
            (name, email, password_hash, role, is_active)
            VALUES (%s, %s, %s, %s, %s)
            """,
            (name, email, password_hash, "OWNER", True)
        )

        connection.commit()
        print("Owner account created successfully!")

    except mysql.connector.Error as error:
        if connection is not None:
            connection.rollback()
        print("Database error:", error)

    finally:
        if cursor is not None:
            cursor.close()

        if connection is not None:
            connection.close()


if __name__ == "__main__":
    create_owner()
