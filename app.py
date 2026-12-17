import json
import os
import secrets

from flask import Flask, flash, redirect, render_template, request, url_for

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY") or secrets.token_urlsafe(48)
FLASHCARDS_FILE = os.environ.get(
    "FLASHCARDS_FILE",
    os.path.join(os.path.dirname(__file__), "flashcards.json"),
)

STARTER_CARDS = [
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


def load_flashcards():
    try:
        with open(FLASHCARDS_FILE, encoding="utf-8") as cards_file:
            cards = json.load(cards_file)
    except FileNotFoundError:
        return [card.copy() for card in STARTER_CARDS]

    required_fields = ("topic", "question", "answer", "explanation")
    if not isinstance(cards, list) or any(
        not isinstance(card, dict)
        or any(not isinstance(card.get(field), str) for field in required_fields)
        for card in cards
    ):
        raise ValueError(f"{FLASHCARDS_FILE} must contain a list of complete flashcards.")
    return cards


def save_flashcards(cards):
    os.makedirs(os.path.dirname(os.path.abspath(FLASHCARDS_FILE)), exist_ok=True)
    temporary_file = FLASHCARDS_FILE + ".tmp"
    with open(temporary_file, "w", encoding="utf-8") as cards_file:
        json.dump(cards, cards_file, indent=2, ensure_ascii=False)
    os.replace(temporary_file, FLASHCARDS_FILE)


@app.route("/")
def index():
    return render_template("index.html", card_count=len(load_flashcards()))


@app.route("/add-card", methods=["GET", "POST"])
def add_card():
    form_values = {
        "topic": request.form.get("topic", "").strip(),
        "question": request.form.get("question", "").strip(),
        "answer": request.form.get("answer", "").strip(),
        "explanation": request.form.get("explanation", "").strip(),
    }

    if request.method == "POST":
        if all(form_values.values()):
            cards = load_flashcards()
            cards.append(form_values)
            save_flashcards(cards)
            flash("Your card was added. Happy studying!", "success")
            return redirect(url_for("study", card=len(cards) - 1))
        error = "Please fill in every field before adding your card."
    else:
        error = None

    return render_template("add_card.html", form_values=form_values, error=error)


@app.route("/study", methods=["GET", "POST"])
def study():
    cards = load_flashcards()
    card_index = request.values.get("card", default=0, type=int) % len(cards)
    card = cards[card_index]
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
        card_count=len(cards),
        next_index=(card_index + 1) % len(cards),
        guess=guess,
        feedback=feedback,
    )


if __name__ == "__main__":
    app.run(debug=True)
