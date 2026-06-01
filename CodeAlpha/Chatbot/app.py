from flask import Flask, render_template, request, jsonify
from datetime import datetime

app = Flask(__name__)

def chatbot_response(message):

    message = message.lower()

    if message in ["hello", "hi", "hey"]:
        return "👋 Hello! Nice to meet you."

    elif "how are you" in message:
        return "😊 I'm doing great. Thanks for asking!"

    elif "name" in message:
        return "🤖 My name is SmartBot."

    elif "creator" in message:
        return "I was created by Sayan using Python."

    elif "time" in message:
        return f"⏰ Current time: {datetime.now().strftime('%I:%M %p')}"

    elif message in ["bye", "exit"]:
        return "👋 Goodbye! Have a nice day."

    else:
        return "❌ Sorry, I don't understand. Try saying hello."


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/get", methods=["POST"])
def get_bot_response():
    userText = request.form["msg"]
    return jsonify(chatbot_response(userText))


if __name__ == "__main__":
    app.run(debug=True)