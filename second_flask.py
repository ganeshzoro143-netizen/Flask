from flask import Flask

app = Flask(__name__)
@app.route("/")
def home():
    return "this home page"
@app.route("/about")
def about():
    return "this about page"
@app.route("/Contact")
def contact():
    return "this is contact page"
if __name__ == "__main__":
    app.run(debug=True)
