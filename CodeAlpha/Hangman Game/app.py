from flask import Flask, request
import random

app = Flask(__name__)

words = ["apple", "tiger", "school", "python", "banana"]

word = random.choice(words)
display = ["_"] * len(word)
used = []
chance = 6
message = "Start guessing one letter at a time"

@app.route("/", methods=["GET", "POST"])
def home():
    global word, display, used, chance, message

    if request.method == "POST":

        if "restart" in request.form:
            word = random.choice(words)
            display = ["_"] * len(word)
            used = []
            chance = 6
            message = "New game started"

        elif "_" not in display:
            message = "You already won! Click Restart Game."

        elif chance == 0:
            message = "Game Over! Click Restart Game."

        else:
            letter = request.form["guess"].lower()

            if letter == "":
                message = "Please enter a letter"

            elif letter in used:
                message = "You already used this letter"

            else:
                used.append(letter)

                if letter in word:
                    for i in range(len(word)):
                        if word[i] == letter:
                            display[i] = letter

                    message = "Correct Guess"

                else:
                    chance -= 1
                    message = "Wrong Guess"

                if "_" not in display:
                    message = "Congratulations! You guessed the word."

                elif chance == 0:
                    message = "Game Over! Correct word was: " + word

    return f"""
    <html>
    <body style="text-align:center; padding-top:50px; font-family:Arial;">

        <h1>Hangman Game</h1>

        <h2>{" ".join(display)}</h2>

        <p><b>Used Letters:</b> {", ".join(used)}</p>
        <p><b>Remaining Chances:</b> {chance}</p>

        <form method="POST">
            <input type="text" name="guess" maxlength="1">
            <button type="submit">Submit</button>
        </form>

        <form method="POST" style="margin-top:10px;">
            <button type="submit" name="restart">Restart Game</button>
        </form>

        <h3>{message}</h3>

    </body>
    </html>
    """

app.run(debug=True)