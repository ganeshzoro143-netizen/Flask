from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "hello ganesh"

@app.route("/about")
def about():
    return "this is about page"

@app.route("/contact")
def contact():
    return "this is my contact page"
if __name__ == "__main__":
    app.run(debug=True)