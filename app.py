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

FILM_CTA_LABEL = "WATCH NOW"

# Empty = "TRAILER COMING SOON". Use an embed link, e.g. https://www.youtube.com/embed/VIDEO_ID
TRAILER_URL = ""

# Empty string = not ready yet (shown as disabled). For now some links go to the homepages.
LINKS = {
    "film": "https://vimeo.com/",
    "instagram": "https://www.instagram.com/",
    "tiktok": "https://www.tiktok.com/",
    "imdb": "https://www.imdb.com/",
}

# Journal entries (placeholder text for now)
JOURNAL = [
    {
        "id": "day-01",
        "layout": "left",
        "body": [
            "Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.",
            "Sed ut perspiciatis unde omnis iste natus error sit voluptatem accusantium doloremque laudantium, totam rem aperiam, eaque ipsa quae ab illo inventore veritatis et quasi architecto beatae vitae dicta sunt explicabo. Nemo enim ipsam voluptatem quia voluptas sit aspernatur aut odit aut fugit, sed quia consequuntur magni dolores eos qui ratione voluptatem sequi nesciunt. Neque porro quisquam est, qui dolorem ipsum quia dolor sit amet.",
        ],
        "images": ["4 / 5", "3 / 2"],
    },
    {
        "id": "day-02",
        "layout": "right",
        "body": [
            "At vero eos et accusamus et iusto odio dignissimos ducimus qui blanditiis praesentium voluptatum deleniti atque corrupti quos dolores et quas molestias excepturi sint occaecati cupiditate non provident, similique sunt in culpa qui officia deserunt mollitia animi, id est laborum et dolorum fuga. Et harum quidem rerum facilis est et expedita distinctio. Nam libero tempore, cum soluta nobis est eligendi optio cumque nihil impedit.",
            "Temporibus autem quibusdam et aut officiis debitis aut rerum necessitatibus saepe eveniet ut et voluptates repudiandae sint et molestiae non recusandae. Itaque earum rerum hic tenetur a sapiente delectus, ut aut reiciendis voluptatibus maiores alias consequatur aut perferendis doloribus asperiores repellat. Quis autem vel eum iure reprehenderit qui in ea voluptate velit esse quam nihil molestiae consequatur, vel illum qui dolorem eum fugiat.",
        ],
        "images": ["16 / 9", "1 / 1", "1 / 1"],
    },
]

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
    return render_template("journal.html", journal=JOURNAL)


@app.route("/epk")
def epk():
    return render_template("epk.html")


@app.route("/contact")
def contact():
    return render_template("contact.html")


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")