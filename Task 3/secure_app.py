from flask import Flask, request
import os
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Credentials are stored using environment variables
USERNAME = os.environ.get("APP_USERNAME", "admin")

# Password is represented by a secure hash
PASSWORD_HASH = os.environ.get(
    "APP_PASSWORD_HASH",
    generate_password_hash("ChangeThisPassword123!")
)


@app.route("/")
def home():
    return """
    <h1>Secure Login Application</h1>

    <form action="/login" method="POST">
        Username: <input type="text" name="username" required><br><br>
        Password: <input type="password" name="password" required><br><br>
        <input type="submit" value="Login">
    </form>
    """


@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")

    if not username or not password:
        return "<h2>Username and password are required.</h2>", 400

    if username == USERNAME and check_password_hash(PASSWORD_HASH, password):
        return "<h2>Login Successful!</h2>"

    return "<h2>Invalid Username or Password</h2>", 401


if __name__ == "__main__":
    app.run(debug=False)