from flask import Flask, render_template

app = Flask(__name__)


# ----- Site data -----

FILM = {
    "title": "Playback",
    "genre": "Psychological / Supernatural Thriller",
    "runtime": "8 minutes",
    "runtime_minutes": 8,
    "year": "2026",
    "country": "United Kingdom",
    "language": "English",
    "writer": "Shae Rozar",
    "director": "[Director name]",
    "logline": "A filmmaker editing alone finds footage of himself in his own room — recorded ten minutes in the future. Every clip he watches comes true.",
    "short_synopsis": "Late at night, alone in his edit suite, exhausted filmmaker Daniel finds clips on his timeline that he never shot: footage of his own room, ten minutes in the future. Every clip plays out exactly as recorded. The harder he tries to break the sequence, the deeper he falls into a time loop of his own making.",
    "press_email": "press@[domain]",
    "director_email": "director@[domain]",
}

FILM_CTA_LABEL = "WATCH THE FILM"

# Empty = "TRAILER COMING SOON". Use an embed link, e.g. https://www.youtube.com/embed/VIDEO_ID
TRAILER_URL = ""

# Empty string = not ready yet (shown as disabled)
LINKS = {"film": "", "instagram": "", "tiktok": "", "imdb": ""}

# Make the data available in every template
app.jinja_env.globals["FILM"] = FILM
app.jinja_env.globals["FILM_CTA_LABEL"] = FILM_CTA_LABEL
app.jinja_env.globals["TRAILER_URL"] = TRAILER_URL
app.jinja_env.globals["LINKS"] = LINKS


# ----- Pages -----

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/journal")
def journal():
    return render_template("journal.html")


@app.route("/epk")
def epk():
    return render_template("epk.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")