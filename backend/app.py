from flask import Flask, render_template

app = Flask(__name__,
            template_folder="../templates",
            static_folder="../static")


@app.route("/")
def home():
    return render_template("index.html")

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/profile")
def profile():
    return render_template("profile.html")

@app.route("/skill")
def skill():
    return render_template("skill.html")

@app.route("/career")
def career():
    return render_template("career.html")

@app.route("/recommend")
def recommend():
    return render_template("recommend.html")
    
@app.route("/gap")
def gap():
    return render_template("gap.html")

if __name__ == "__main__":
    app.run(debug=True)
