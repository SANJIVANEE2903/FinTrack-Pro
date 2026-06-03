import bcrypt
from app.database.connection import get_connection
from app.utils.validators import validate_email, validate_password


class AuthService:

    @staticmethod
    def register_user(username, email, password):

        if not validate_email(email):
            raise ValueError("Invalid email")

        if not validate_password(password):
            raise ValueError("Password must be at least 8 characters")

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT id FROM users WHERE username = ?", (username,))
        if cursor.fetchone():
            conn.close()
            raise ValueError("Username already exists")

        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

        cursor.execute("""
            INSERT INTO users(username, email, password_hash)
            VALUES (?, ?, ?)
        """, (username, email, hashed.decode()))

        conn.commit()
        conn.close()

        return True

    @staticmethod
    def login_user(username, password):

        conn = get_connection()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()
        conn.close()

        if not user:
            return None

        if bcrypt.checkpw(password.encode(), user["password_hash"].encode()):
            return {
                "id": user["id"],
                "username": user["username"]
            }

        return None