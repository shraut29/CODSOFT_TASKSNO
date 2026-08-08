from flask import Flask, request

app = Flask(__name__)

# Vulnerable: Hardcoded credentials
USERNAME = "admin"
PASSWORD = "admin123"

@app.route("/")
def home():
    return """
    <h2>Vulnerable Login Application</h2>

    <form action="/login" method="POST">
        Username: <input type="text" name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        <input type="submit" value="Login">
    </form>
    """

@app.route("/login", methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")

    if username == USERNAME and password == PASSWORD:
        return "<h2>Login Successful!</h2>"

    return "<h2>Invalid Username or Password</h2>"

if __name__ == "__main__":
    app.run(debug=True)