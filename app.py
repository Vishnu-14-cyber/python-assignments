from flask import Flask

app = Flask(__name__)

# 1. Home page
@app.route("/")
def home():
    return "<h1>College FAQ Helper</h1><p>It works</p>"

# 2. About page
@app.route("/about")
def about():
    return "<h1>About College FAQ Helper</h1>"

# 3. Dynamic name
@app.route("/about/<name>")
def about_name(name):
    return f"<h1>Built by {name}</h1>"
if __name__ == "__main__":
    app.run(debug=True)