from flask import Flask, request
import sqlite3

app = Flask(__name__)

@app.route('/')
def index():
    return 'Hola mundo!'

def get_user(user_id):
    """Versión segura con parámetro."""
    conn = sqlite3.connect("app.db")
    cursor = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,))
    return cursor.fetchone()

if __name__ == "__main__":
    app.run()