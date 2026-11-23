
from flask import Flask, render_template

app = Flask(__name__)



LINKS = {"film": "", "instagram": "", "tiktok": "", "imdb": ""}


app.jinja_env.globals["LINKS"] = LINKS



# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Journal page
@app.route("/journal")
def journal():
    return render_template("journal.html")


# Press Kit page
@app.route("/epk")
def epk():
    return render_template("epk.html")


# Contact page (the form handling comes in a later step)
@app.route("/contact")
def contact():
    return render_template("contact.html")


# Privacy policy page
@app.route("/privacy")
def privacy():
    return render_template("privacy.html")