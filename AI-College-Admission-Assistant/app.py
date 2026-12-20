from flask import Flask, render_template, request, jsonify
from chatbot import get_response, check_eligibility

app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json()

    user_message = data.get("message", "").strip()

    if not user_message:
        return jsonify({"response": "Please enter a message."})

    bot_response = get_response(user_message)

    return jsonify({"response": bot_response})

@app.route("/eligibility", methods=["POST"])
def eligibility():

    data = request.get_json()

    course = data.get("course", "").strip()
    percentage = data.get("percentage")

    try:
        percentage = float(percentage)

        if not 0 <= percentage <= 100:
            return jsonify({
                "response": "Percentage must be between 0 and 100."
            })

        result = check_eligibility(course, percentage)

        return jsonify({"response": result})

    except (ValueError, TypeError):
        return jsonify({
            "response": "Please enter a valid percentage."
        })
if __name__ == "__main__":
    app.run(debug=True)