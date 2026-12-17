# Study Grove

Study Grove is a small, beginner-friendly flashcard app built with Python and Flask. Students can create flashcards about any topic, practice their answers, and review their own explanations.

The app stores starter and user-added cards in a JSON file, so it does not need a database. Cards remain available after the app restarts. Bootstrap 5 is loaded from its CDN for responsive styling.

## Run locally

1. Install the packages with `pip install -r requirements.txt`.
2. Start the app with `python app.py`.
3. Open `http://127.0.0.1:5000` in your browser.

The development server uses Flask's debug mode. For deployment, use a production server such as Gunicorn.

## Deploy on Render

In your Render web service's **Environment** settings, add a variable named `SECRET_KEY` and paste in a newly generated, private value. Flask uses this setting to sign session data; the app generates a temporary key automatically when `SECRET_KEY` is not set locally.

To keep added cards after a Render deploy or restart, attach a persistent disk to the web service with the mount path `/var/data`, then set `FLASHCARDS_FILE` to `/var/data/flashcards.json` in the service's **Environment** settings. Without a persistent disk, Render's normal filesystem can be reset when the service is redeployed.
