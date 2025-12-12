from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
import os

app = Flask(__name__)
app.secret_key = "your-secret-key"

# Db config
app.config['SQLALCHEMY_DATABASE_URI'] = "mysql+pymysql://user:password@host/database"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Login 


# ---- ROUTES ----

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/about_me")
def about():
    return render_template("about_me.html")

@app.route("/skills")
def skills():
    return render_template("skills.html")

@app.route("/studies")
def studies():
    return render_template("studies.html")

@app.route("/experience")
def experience():
    return render_template("experience.html")

@app.route("/projects")
def projects():
    return render_template("projects.html")


# auth 

@app.route("/login")
def login():
    return render_template("auth/login.html")

@app.route("/logout")
def logout():
    return "Logout logic here"


if __name__ == "__main__":
    app.run(debug=True)