import os
import secrets

from flask import Flask, render_template, request

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_urlsafe(48)

FLASHCARDS = [
    {
        "topic": "Python variables",
        "question": "How do you store a value so you can use it later in Python?",
        "answer": "Give the value a name with an equals sign, like score = 10.",
        "explanation": (
            "A variable is a name that points to a value. In score = 10, "
            "the name score lets your program refer to the number 10 later."
        ),
    },
    {
        "topic": "Python lists",
        "question": "What is a Python list useful for?",
        "answer": "A list stores an ordered collection of values, like colors = ['red', 'blue'].",
        "explanation": (
            "A list keeps multiple values together in a specific order. "
            "You can read or change items by their position, starting at index 0."
        ),
    },
    {
        "topic": "Flask routes",
        "question": "What does a Flask route connect?",
        "answer": "A route connects a web address to a Python function that handles it.",
        "explanation": (
            "When someone visits a URL, Flask looks for a matching route. "
            "The route's function decides what response or page to send back."
        ),
    },
]


@app.route("/")
def index():
    return render_template("index.html", card_count=len(FLASHCARDS))


@app.route("/study", methods=["GET", "POST"])
def study():
    card_index = request.values.get("card", default=0, type=int) % len(FLASHCARDS)
    card = FLASHCARDS[card_index]
    guess = ""
    feedback = None

    if request.method == "POST":
        guess = request.form.get("guess", "").strip()
        if guess:
            feedback = "Good effort! Compare your answer with the example below."
        else:
            feedback = "No worries—take a look at the answer and explanation below."

    return render_template(
        "study.html",
        card=card,
        card_index=card_index,
        next_index=(card_index + 1) % len(FLASHCARDS),
        guess=guess,
        feedback=feedback,
    )


@app.route("/explain", methods=["GET", "POST"])
def explain():
    selected_topic = request.values.get("topic", "")
    selected_card = next(
        (card for card in FLASHCARDS if card["topic"] == selected_topic),
        None,
    )
    return render_template(
        "explain.html",
        topics=FLASHCARDS,
        selected_topic=selected_topic,
        selected_card=selected_card,
    )


if __name__ == "__main__":
    app.run(debug=True)
