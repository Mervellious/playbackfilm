import os
import re
from datetime import datetime, timezone
from flask_sqlalchemy import SQLAlchemy

from flask import Flask, render_template, request, redirect, url_for , Response
from flask_wtf.csrf import CSRFProtect

app = Flask(__name__)

# Secret key for CSRF protection 
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-only-secret-key")

#  CSRF check
csrf = CSRFProtect(app)
# Database (Neon PostgreSQL)
db_url = os.environ.get("DATABASE_URL", "")
db_url = db_url.replace("postgresql://", "postgresql+psycopg://", 1)
app.config["SQLALCHEMY_DATABASE_URI"] = db_url
app.config["SQLALCHEMY_ENGINE_OPTIONS"] = {"pool_pre_ping": True}
db = SQLAlchemy(app)


# Press kit downloads table
class PresskitDownload(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=False)
    last_name = db.Column(db.String(50), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))



with app.app_context():
    db.create_all()

# ----- Site data -----


# The live address of the site (used in the sitemap and canonical links)
SITE_URL = "https://playbackfilm.onrender.com"

FILM = {
    "title": "Playback",
    "genre": "Psychological / Supernatural Thriller",
    "runtime": "8 minutes",
    "runtime_minutes": 8,
    "year": "2026",
    "country": "United Kingdom",
    "language": "English",
    "writer": "Shae Rozar",
    "director": "Shae Rozar",
    "logline": "A filmmaker editing alone finds footage of himself in his own room, recorded two minutes in the future. Every clip he watches comes true. By the time he understands what's happening, it's already too late to stop it.",
    "short_synopsis": "Late at night, alone in his edit suite, exhausted filmmaker Daniel finds clips on his timeline that he never shot: footage of his own room, ten minutes in the future. Every clip plays out exactly as recorded. The harder he tries to break the sequence, the deeper he falls into a time loop of his own making.",
    "synopsis": "At 21:37, an exhausted filmmaker, Daniel, sets up an unpowered camera with no SD card in a dark edit suite and begins working on a Premiere Pro timeline. Preceded by an unexplained ripple in his cup of water, a mysterious video file suddenly appears on his track, showing him sitting in the exact same room two minutes in the future. As the clock hits 21:39, Daniel tries to resist the footage, but more clips appear and play on their own. As the clips escalate, revealing a disturbed room and a shadowy figure behind him, Daniel holds down the PC power button to kill the screen, but the monitor flickers back on by itself. A final clip shows his future self walking up behind the chair and placing a hand on his shoulder. At that exact moment, a real hand grabs him in the dark, and the empty camera's red recording light blinks on.",
    "press_email": "press.playbackshort@gmail.com",
    "director_email": "playbackshort@gmail.com",
}

FILM_CTA_LABEL = "WATCH THE FILM"

# Empty = "TRAILER COMING SOON". Use an embed link, e.g. https://www.youtube.com/embed/VIDEO_ID
TRAILER_URL = ""

# Empty string = not ready yet (shown as disabled). For now some links go to the homepages.
LINKS = {
    "film": "https://vimeo.com/",
    "instagram": "https://www.instagram.com/",
    "tiktok": "https://www.tiktok.com/",
    "imdb": "https://www.imdb.com/",
}

# Journal intro and entries
JOURNAL_INTRO = [
    "Every industry has a side you don't always get to see. 🎬",
    "Through Director's Diary, I'm sharing mine as a filmmaker: real experiences, honest insights, useful knowledge, and things I've learned along the way.",
    "No lectures, just perspectives from behind the camera.",
    "We shot Playback, an 8-minute psychological thriller short film, in one edit suite at SAE Institute London, in one day, on a Blackmagic camera. Here's how that day actually went.",
]

JOURNAL = [
    {
        "id": "before-the-shoot",
        "layout": "full",
        "banner": "",
        "titles": ["Before the shoot: where the short film idea came from"],
        "images": [],
        "sections": [
            {
                "heading": "",
                "paragraphs": [
                    "I wrote Playback in the kind of room it's set in. If you've ever edited a film at 9pm, you know it: cold coffee, a timeline that won't behave, the hum of the computer tower. One night I caught myself thinking, what if a clip showed up on my timeline that I never imported? That question became the whole short film idea.",
                    "The first version was bigger. Daniel ran out into a corridor, and there was a second character on the phone. I cut both. The rule I gave myself was one actor, one room, one day. A single-location short film can look like a budget compromise, but this story is about being trapped. Leaving the room would have let the tension out. And some of the best short films I've watched never leave one space.",
                    "One room also keeps the numbers realistic. Whether you're looking at BFI short film funding or crowdfunding, a script with one actor and one location is much easier to fund and schedule.",
                    "Our producer Jarred Du Toit and I broke the script down into 30 shots. Karim Habib came on as 1st AD and also recorded sound, which on a small short film production is a very normal double job. We grouped the shots into three blocks: the \"future footage\" and wide masters, then Chris's close-ups, then the monitor and prop inserts.",
                ],
                "list": [],
            },
        ],
    },
    {
        "id": "shoot-day",
        "layout": "right",
        "banner": "17 November, 12:00: crew call, here we go!",
        "titles": ["Filmmaking: shooting a night scene in the afternoon"],
        "images": ["journal-shoot.jpg"],
        "image_alt": "The edit suite set up for the Playback shoot",
        "sections": [
            {
                "heading": "",
                "paragraphs": [
                    "The script says NIGHT. We shot from 1pm to 5pm. We blacked out the window and let the monitors do most of the lighting, with one soft lamp on the desk for Daniel's face. When your film is set in an edit suite, the screens are your key light.",
                ],
                "list": [],
            },
            {
                "heading": "Why we shot the ending first",
                "paragraphs": [
                    "In the story, the room ends up wrecked: a lamp on the floor, papers everywhere. Once you knock that lamp over, you can't get the clean room back without losing time to reset. So the first thing we shot was the \"future footage\" with the room still tidy. We also took continuity photos of the desk during setup, which saved us twice later in the day.",
                    "It felt strange. Chris played Daniel's last moments before his first ones. Shooting out of order is normal in filmmaking, but in a story about time loops it was a bit too fitting.",
                ],
                "list": [],
            },
            {
                "heading": "The Blackmagic camera and the screens",
                "paragraphs": [
                    "There were two cameras in the room: the Blackmagic we were shooting on, and the \"dead\" camera on the tripod that belongs to the story. More than once someone tried to check the wrong one.",
                    "Filming monitors is harder than it looks. Our first test shots had a faint flicker on the screens. We fixed it by adjusting the shutter and turning the monitor brightness down, so the screen image didn't burn out next to Chris's face. My advice: test your screens on camera before the shoot day, not at 13:05 with your actor waiting.",
                ],
                "list": [],
            },
            {
                "heading": "16:30: room tone and backups",
                "paragraphs": [
                    "The last half hour was pickups, one minute of room tone and footage checks. If you've never recorded room tone: everyone stands completely still while sound records the empty room. It feels silly, and your editor will thank you for it.",
                    "We backed up all the footage before anyone touched a cable. Then we struck the set and cleaned the room. It's a working edit suite, and someone else needed it the next morning. Wrap was at 17:30.",
                ],
                "list": [],
            },
        ],
    },
    {
        "id": "what-i-learned",
        "layout": "wide",
        "banner": "",
        "titles": [],
        "images": [],
        "sections": [
            {
                "heading": "What I learned: short film tips for new filmmakers",
                "paragraphs": [],
                "list": [
                    "One location is a writing decision, not only a budget one. If the story is about being trapped, the walls do half the work.",
                    "Schedule by the state of the set, not script order. Clean room first, wrecked room last.",
                    "Test your screens on camera before the shoot. Flicker and blown-out monitors are easy to fix in prep and painful to fix in post.",
                    "Make props safe for the room. A paper cup instead of a glass kept the shoot calm.",
                    "Always record room tone. One awkward minute of silence saves hours in the edit.",
                    "Read the boring part of the call sheet. Transport, weather and the nearest hospital only feel unimportant until you need them.",
                ],
            },
            {
                "heading": "Learning filmmaking in London",
                "paragraphs": [
                    "I made Playback as a student at SAE Institute London. If you're searching for filmmaking classes near you, my honest advice is to look at what kit and rooms a course lets you book. Having an edit suite for a full day is what made this short film possible.",
                ],
                "list": [],
                                "link": {"text": "Visit SAE Institute London ↗", "url": "https://sae.edu/gbr/campuses/london-campus"},
            },
            {
                "heading": "What's next: post-production and festivals",
                "paragraphs": [
                    "Now Playback goes into post-production, which means I'm back in an edit suite late at night. I'm trying not to think about it too much. 😅",
                    "Once it's finished, we'd love to take it to short film festivals, and the London Short Film Festival is top of my list.",
                    "In the next Director's Diary I'll share how the edit and sound design are coming together, including how we're building those distorted \"future footage\" echoes. Follow along here on the journal.",
                ],
                "list": [],
            },
        ],
    },
]

# Press Kit data

CREDITS = [
    
    {"role": "Director & Writer", "name": "Shae Rozar"},
    {"role": "Lead Actor", "name": "Christopher Alexander Spurgeon"},
    {"role": "Producer, DOP & Editor", "name": "Jarred Du Toit"},
    {"role": "1st Assistant Director & Sound Recordist", "name": "Karim Habib"},
]

# Crew page data
CREW = [
    {
        "role": "Director & Writer",
        "name": "Shae Rozar",
        "bio": "Shae Rozar is the director of Playback, guiding the film's shoot. Shae focused on performance-driven tension, claustrophobic framing, and the escalating paranoia of isolation.",
    },
    {
        "role": "Producer, DOP & Editor",
        "name": "Jarred Du Toit",
        "bio": "Jarred Du Toit is both the Producer and Editor on Playback. Overseeing the production workflow and post-production assembly, he shapes the pacing, timeline glitches, and suspense of the cut.",
    },
    {
        "role": "1st Assistant Director & Sound Recordist",
        "name": "Karim Habib",
        "bio": "Karim Habib authored Playback's pre-production logistics like the script breakdown, location risk assessment, shoot schedule and call sheet while running a punctual, hazard-free set at SAE. Doubling as Sound Recordist, he captured the film's room tone and isolated diegetic Foley stems, alongside managing merchandise fulfillment for the crowdfunding campaign.",
    },
    {
        "role": "Lead Actor",
        "name": "Christopher Alexander Spurgeon",
        "bio": "Christopher Alexander Spurgeon stars as Daniel (and Future Daniel), carrying Playback's narrative as an exhausted filmmaker editing alone late at night. His performance anchors the film's escalating psychological dread as he confronts future footage of himself in his own edit suite.",
    },
]

TECH_SPECS = [
    {"label": "Runtime", "value": "8 Minutes"},
    {"label": "Genre", "value": "Psychological / Supernatural Thriller"},
    {"label": "Shooting Format", "value": "4K"},
    {"label": "Exhibition Formats", "value": "2K DCP, Apple ProRes, H.264 MP4 Screeners"},
    {"label": "Audio", "value": "48kHz / 24-bit Stereo & M&E Stems"},
    {"label": "Language", "value": "English"},
    {"label": "Country of Production", "value": "United Kingdom"},
    {"label": "Target Premiere", "value": "FrightFest / Fantasia International Film Festival"},
]

STILLS = [
    {"file": "still-01.jpg", "alt": "Daniel frowning at his desk, seen from above"},
    {"file": "still-02.jpg", "alt": "Daniel staring at the screen between two monitors"},
    {"file": "still-03.jpg", "alt": "Over-the-shoulder view of Daniel editing"},
    {"file": "still-04.jpg", "alt": "Daniel in a hood in the doorway, holding a tripod"},
    {"file": "still-05.jpg", "alt": "Daniel from behind, alone at his editing desk"},
]

 # Contact form topics
TOPICS = ["FESTIVAL", "PRESS", "DISTRIBUTION", "JUST SAYING HI"]

# Make the data available in every template
app.jinja_env.globals["FILM"] = FILM
app.jinja_env.globals["FILM_CTA_LABEL"] = FILM_CTA_LABEL
app.jinja_env.globals["TRAILER_URL"] = TRAILER_URL
app.jinja_env.globals["LINKS"] = LINKS
app.jinja_env.globals["SITE_URL"] = SITE_URL


# ----- Contact form helpers -----

EMAIL_PATTERN = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
TIMECODE_PATTERN = r"^\d{2}:\d{2}:\d{2}:\d{2}$"


def check_contact_form(form):
    """Read the form and return the values and any error messages."""
    values = {
        "topic": form.get("topic", ""),
        "name": form.get("name", "").strip(),
        "email": form.get("email", "").strip(),
        "message": form.get("message", "").strip(),
        "consent": form.get("consent", "") == "yes",
    }
    errors = {}

    if values["topic"] not in TOPICS:
        errors["topic"] = "Choose what your message is about."

    if values["name"] == "":
        errors["name"] = "Enter your name."
    elif len(values["name"]) > 100:
        errors["name"] = "Keep your name under 100 characters."

    if values["email"] == "":
        errors["email"] = "Enter your email address."
    elif len(values["email"]) > 254 or not re.match(EMAIL_PATTERN, values["email"]):
        errors["email"] = "Enter a valid email address, like name@example.com."

    if values["message"] == "":
        errors["message"] = "Write your message."
    elif len(values["message"]) > 5000:
        errors["message"] = "Keep your message under 5000 characters."

    if not values["consent"]:
        errors["consent"] = "Tick the box so we can store your message and reply."

    return values, errors


def save_contact_message(data):
    """For now, print the message. The database comes later."""
    print("New contact message:", data)


def make_timecode(elapsed_text):
    """Turn seconds (e.g. '84.3') into HH:MM:SS:FF at 24 fps."""
    try:
        seconds = float(elapsed_text)
    except ValueError:
        return "00:00:00:00"

    if not (0 <= seconds < 360000):
        return "00:00:00:00"

    hours = int(seconds // 3600)
    minutes = int(seconds % 3600 // 60)
    secs = int(seconds % 60)
    frames = int((seconds % 1) * 24)
    return f"{hours:02d}:{minutes:02d}:{secs:02d}:{frames:02d}"


# ----- Pages -----

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/journal")
def journal():
    return render_template("journal.html", intro=JOURNAL_INTRO, journal=JOURNAL)


@app.route("/epk")
def epk():
    return render_template("epk.html", credits=CREDITS, specs=TECH_SPECS, stills=STILLS)
# Press kit download form
@app.route("/presskit", methods=["POST"])
def presskit_download():
    first_name = request.form.get("first_name", "").strip()
    last_name = request.form.get("last_name", "").strip()
    email = request.form.get("email", "").strip()
    consent = request.form.get("consent")

    
    if request.form.get("website"):
        return redirect(url_for("epk"))

    # Simple validation
    email_ok = re.match(r"[^@\s]+@[^@\s]+\.[^@\s]+$", email)
    if not first_name or not last_name or not email_ok or not consent:
        return redirect(url_for("epk", form_error=1, _anchor="press-contact"))
  
    # Save to database
    download = PresskitDownload(first_name=first_name, last_name=last_name, email=email)
    db.session.add(download)
    db.session.commit() 

    
    return redirect(url_for("epk", downloaded=1, _anchor="press-contact"))
@app.route("/crew")
def crew():
    return render_template("crew.html", crew=CREW)



@app.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        timecode = make_timecode(request.form.get("elapsed", ""))


        if request.form.get("website", "") != "":
            return redirect(url_for("contact", sent=1, tc=timecode))

        values, errors = check_contact_form(request.form)

        # Errors:
        if errors:
            return render_template("contact.html", topics=TOPICS, values=values, errors=errors)

        save_contact_message(values)
        return redirect(url_for("contact", sent=1, tc=timecode))

    # Success state:
    sent = request.args.get("sent") == "1"
    timecode = request.args.get("tc", "")
    if not re.match(TIMECODE_PATTERN, timecode):
        timecode = "00:00:00:00"

    return render_template("contact.html", topics=TOPICS, values={}, errors={}, sent=sent, timecode=timecode)


@app.route("/privacy")
def privacy():
    return render_template("privacy.html")

    

# ----- SEO files -----

# Sitemap for search engines
@app.route("/sitemap.xml")
def sitemap():
    pages = ["/", "/journal", "/epk", "/crew", "/contact", "/privacy"]
    xml = render_template("sitemap.xml", site_url=SITE_URL, pages=pages)
    return Response(xml, mimetype="application/xml")



@app.route("/robots.txt")
def robots():
    text = "User-agent: *\nAllow: /\n\nSitemap: " + SITE_URL + "/sitemap.xml\n"
    return Response(text, mimetype="text/plain")