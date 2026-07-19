import bcrypt
from db import get_connection

def register_user(name, email, password):
    conn = get_connection()
    cursor = conn.cursor()

    hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())

    cursor.execute(
        "INSERT INTO users(name,email,password) VALUES(%s,%s,%s)",
        (name, email, hashed.decode())
    )

    conn.commit()
    conn.close()


def login_user(email, password):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT password FROM users WHERE email=%s",
        (email,)
    )

    user = cursor.fetchone()

    conn.close()

    if user:
        return bcrypt.checkpw(password.encode(), user[0].encode())

    return False