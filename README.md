# Study Grove

Study Grove is a small, beginner-friendly flashcard app built with Python and Flask. Students can practice with short study cards, write down a guess, and compare it with an example answer and explanation. The topic helper also provides plain-language explanations for Python variables, lists, and Flask routes.

The app keeps its sample learning content in a Python list, so it does not need a database. Bootstrap 5 is loaded from its CDN for responsive styling.

## Run locally

1. Install the packages with `pip install -r requirements.txt`.
2. Start the app with `python app.py`.
3. Open `http://127.0.0.1:5000` in your browser.

The development server uses Flask's debug mode. For deployment, use a production server such as Gunicorn.
