from flask import Flask, request

app = Flask(__name__)

# GET method - Home page
@app.route("/", methods=["GET"])
def home():
    return """
    <h1>College FAQ Helper</h1>

    <form action="/submit" method="POST">
        <label>Enter your name:</label>
        <input type="text" name="username" required>
        <button type="submit">Submit</button>
    </form>
    """


# POST method - Receive form data
@app.route("/submit", methods=["POST"])
def submit():
    name = request.form.get("username")

    return f"<h1>Welcome, {name}!</h1>"


if __name__ == "__main__":
    app.run(debug=True)