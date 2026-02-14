import random
i=random.randint(1,100)
a=-1
guess = 0
while (a!=i):
     guess += 1
     a=int(input("guess a number ="))
     if(a>i):
        print ("the no you have enter is big")
     else:
       print ("the no you have enter is small")
print(f"the correct no and answer is {i} and the no of attempt you take to find the correct answer are  {guess} ")
from flask import Flask, render_template, request
import random

app = Flask(__name__)

number_to_guess = random.randint(1, 100)
attempts = 0

@app.route("/", methods=["GET", "POST"])
def index():
    global number_to_guess, attempts
    message = ""

    if request.method == "POST":
        guess = int(request.form["guess"])
        attempts += 1
        if guess < number_to_guess:
            message = "Too low!"
        elif guess > number_to_guess:
            message = "Too high!"
        else:
            message = f"🎉 Correct! You guessed it in {attempts} attempts."
            number_to_guess = random.randint(1, 100)
            attempts = 0

    return render_template("index.html", message=message)

if __name__ == "__main__":
    app.run(debug=True)
