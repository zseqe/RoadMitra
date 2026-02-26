from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# -------------------------------
# Load trained ML components
# -------------------------------

with open("civic_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("tfidf_vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

with open("label_encoder.pkl", "rb") as f:
    label_encoder = pickle.load(f)

# Emoji mapping
EMOJI_MAP = {
    "Road": "🚧",
    "Electricity": "⚡",
    "Water": "🚰",
    "Sanitation": "🗑️",
    "Sewerage": "💧",
    "Traffic": "🚦",
    "Municipal": "🏛️"
}

CONFIDENCE_THRESHOLD = 0.35  # adjust if needed

# -------------------------------
# Main route
# -------------------------------

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    error = None

    if request.method == "POST":
        complaint = request.form.get("complaint", "").strip()

        # ❌ Empty input
        if not complaint:
            error = "⚠️ Please enter a complaint."

        else:
            vec = vectorizer.transform([complaint])

            # Get probabilities
            probs = model.predict_proba(vec)[0]
            max_prob = max(probs)

            # ❌ Low confidence → nonsense input
            if max_prob < CONFIDENCE_THRESHOLD:
                error = "❌ Invalid or unclear complaint. Please describe the issue clearly."

            else:
                pred = model.predict(vec)
                department = label_encoder.inverse_transform(pred)[0]

                emoji = EMOJI_MAP.get(department, "")
                prediction = f"{emoji} {department}"

    return render_template("index.html",
                           prediction=prediction,
                           error=error)


if __name__ == "__main__":
    app.run(debug=True)