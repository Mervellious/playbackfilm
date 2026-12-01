# Playback — website

Website for **Playback**, an 8-minute psychological thriller short film written and directed by Shae Rozar.

**Live site:** https://playbackfilm.onrender.com

Built as a student project at SAE Institute London.

## Pages

- **Home** — "hidden camera" hero video (click to watch), the film's synopsis and key facts, trailer area
- **Journal** — Director's Diary: how the film was shot in one room, in one day
- **Press Kit** — key facts, synopsis, cast & crew, stills gallery, poster, technical specs and a downloadable press kit
- **Contact** — contact form with checks in the browser and on the server
- **Privacy policy**

## Built with

- Python **Flask** and **Jinja** templates
- Plain **CSS** (one file, no framework)
- Vanilla **JavaScript** (no libraries)
- **Flask-WTF** for CSRF protection on the contact form
- **Gunicorn** to run the site on **Render**

## Run it locally (macOS)

```bash
git clone https://github.com/Mervellious/playbackfilm.git
cd playbackfilm
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
flask --app app run --debug --port 5001
```

Then open http://127.0.0.1:5001

## Project structure

```
playbackfilm/
├── app.py              # routes, site data and contact form checks
├── requirements.txt
├── templates/          # Jinja templates (base layout, one file per page, sitemap.xml)
└── static/
    ├── css/style.css
    ├── js/main.js      # menu, hero video, trailer, stills gallery
    ├── js/contact.js   # contact form checks and timecode
    └── img/  video/  presskit/
```

## SEO

- Unique title and meta description on every page, written around a keyword plan:
  - Home: *playback short film*, *psychological thriller*, *horror short film*
  - Journal: *short film in one day*, *filmmaking*, *film course*, *short film festival*
  - Press Kit: *playback 2026 EPK*, *short film press kit*
- `sitemap.xml` and `robots.txt`
- Canonical links
- Alt text on images
- Internal links between pages (Home → Journal, Journal → Contact)
- Outbound links to SAE Institute London and MovieCat
- Backlink from MovieCat (moviecats.netlify.app)
- Site verified and sitemap submitted in Google Search Console

## Accessibility

- One `<h1>` per page and semantic HTML
- Visible focus outline and full keyboard support
- Labels and error messages on every form field
- Nothing plays automatically; animations turn off with "reduce motion"

## Deploy

The site runs on Render (free web service) and deploys automatically on every push to `main`.

- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn app:app`
- Environment variable: `SECRET_KEY`

The free plan sleeps after 15 minutes without visitors, so the first load can take about 50 seconds.

## Coming next

- Database for contact messages and journal entries

## Credits

Website designed and developed by [Merve Uzuner](https://www.merveuzuner.co.uk).