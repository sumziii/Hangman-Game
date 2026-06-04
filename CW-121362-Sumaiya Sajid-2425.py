import turtle
import random
from words import word_list

# Set up Turtle screen
t = turtle.Turtle()
t.speed(0)
screen = turtle.Screen()
screen.bgcolor ("#f0f8ff")
screen.title("Let's Play Hangman!")
t.pencolor("#25344f")
t.pensize("5")

def get_word():
    return random.choice(word_list).upper()


def draw_hangman(tries):
    t.penup()
    t.goto(-100, -150)
    t.pendown()

    # Base with support
    t.goto(100, -150)
    t.goto(0, -150)
    t.goto(0, 200)
    t.goto(50, 200)
    t.goto(50, 150)
    
    if tries <= 10:  # Rope
        t.goto(50, 150)
    if tries <= 9:  # Head
        t.penup()
        t.goto(50, 110)
        t.pendown()
        t.circle(20)
    if tries <= 8:  # Upper torso
        t.penup()
        t.goto(50, 110)
        t.pendown()
        t.goto(50, 50)
    if tries <= 7:  # Left arm
        t.penup()
        t.goto(50, 80)
        t.pendown()
        t.goto(20, 70)
    if tries <= 6:  # Right arm
        t.penup()
        t.goto(50, 80)
        t.pendown()
        t.goto(80, 70)
    if tries <= 5:  # Lower torso
        t.penup()
        t.goto(50, 50)
        t.pendown()
        t.goto(50, 20)
    if tries <= 4:  # Left leg
        t.penup()
        t.goto(50, 20)
        t.pendown()
        t.goto(30, -10)
    if tries <= 3:  # Right leg
        t.penup()
        t.goto(50, 20)
        t.pendown()
        t.goto(70, -10)
    if tries <= 2:  # Left foot
        t.penup()
        t.goto(30, -10)
        t.pendown()
        t.goto(20, -20)
    if tries <= 1:  # Right foot
        t.penup()
        t.goto(70, -10)
        t.pendown()
        t.goto(80, -20)


def play(word):
    word_completion = "_" * len(word) #Initializes the word with underscores for each letter.
    guessed = False
    guessed_letters = []
    guessed_words = []
    tries = 10

    turtle.clear()
    t.reset()
    t.speed(0)
    t.penup()
    t.goto(-200, 250)
    t.pendown()
    t.write(f"Word has {len(word)} letters", font=("Arial", 16, "normal"))

    while not guessed and tries > 0:
        guess = turtle.textinput("Hangman", f"Guess a letter or word (Tries left: {tries})\n{word_completion}").upper()

        if guess and guess.isalpha():
            if len(guess) == 1:           # Check for single letter guesses
                if guess in guessed_letters:
                    turtle.textinput("Info", f"Letter '{guess}' already guessed.")
                elif guess not in word:
                    t.pencolor("#ff4500")
                    tries -= 1
                    guessed_letters.append(guess)
                    draw_hangman(tries)
                else:
                    t.pencolor("#228b22")
                    guessed_letters.append(guess)
                    word_as_list = list(word_completion)
                    indices = [i for i, letter in enumerate(word) if letter == guess]
                    for index in indices:
                        word_as_list[index] = guess
                    word_completion = "".join(word_as_list)
                    if "_" not in word_completion:
                        guessed = True

            elif len(guess) == len(word):              # Check for full word guesses
                if guess in guessed_words:
                    turtle.textinput("Info", f"Word '{guess}' already guessed.")
                elif guess != word:
                    tries -= 1
                    guessed_words.append(guess)
                    draw_hangman(tries)
                else:
                    guessed = True
                    word_completion = word
            else:
                turtle.textinput("Error", "Invalid guess. Enter a single letter or full word.")

        # Clear the specific area before rewriting
        t.penup()
        t.goto(-300, 300)
        t.fillcolor("#f0f8ff")
        t.begin_fill()
        t.goto(300, 300)
        t.goto(300, 250)
        t.goto(-300, 250)
        t.goto(-300, 300)
        t.end_fill()
        t.pendown()
        t.write(f"Word: {word_completion}", font=("Arial", 16, "normal"))
        
        t.penup()
        t.goto(-300, 270)
        t.fillcolor("#f0f8ff")
        t.begin_fill()
        t.goto(300, 270)
        t.goto(300, 240)
        t.goto(-300, 240)
        t.goto(-300, 270)
        t.end_fill()
        t.pendown()
        
        t.write(f"Tries left: {tries}", font=("Arial", 16, "normal"))

    if guessed:
        turtle.textinput("Game Over", f"Congrats! You guessed the word '{word}'. You win!")
    else:
        turtle.textinput("Game Over", f"Out of tries! The word was '{word}'. Try again!")



def main():
    while True:
        word = get_word()
        play(word)
        again = turtle.textinput("Play Again?", "Do you want to play again? (Y/N)").upper()
        if again != "Y":
            break
    turtle.done()


if __name__ == "__main__":
    main()
