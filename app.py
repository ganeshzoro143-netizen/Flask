from flask import Flask,render_template,request

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")

@app.route("/contact", methods=["GET","POST"])
def contact():
    if request.method == "POST":
        name=request.form["name"]
        email=request.form["email"]
        phone=request.form["phone"]
        message=request.form["message"]
        return render_template(
            "success.html",
            name=name,
            email=email,
            phone=phone,
            message=message
        )
    return render_template("contact.html")

if __name__ == "__main__":
        app.run(debug=True)
