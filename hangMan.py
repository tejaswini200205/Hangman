import random
from words import word_list

stages = [
    """
       ------
       |    |
       |    O
       |   /|\\
       |   / \\
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |   /
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|\\
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |   /|
       |
       |
    --------
    """,
    """
       ------
       |    |
       |    O
       |
       |
       |
    --------
    """,
    """
       ------
       |    |
       |
       |
       |
       |
    --------
    """
]

lives = 5
choosen_word = random.choice(word_list)
word_length = len(choosen_word)

placeholder = ""
for i in range(word_length):
   placeholder += "_"
print(placeholder)
display = ""
game_over = False
correct_letters = []

while not game_over:
    guess = input("Guess a letter: ").lower()

    display = "" 

    for letter in choosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(letter)

        elif letter in correct_letters:
            display += letter

        else:
            display += "_"

    print(display)

    if guess not in choosen_word:
        lives -= 1
        if lives == 0:
            game_over = True
            print("You Lose.\n")
            print(f'THE WORD IS "{choosen_word.upper()}" !!!')

    if "_" not in display:
        game_over = True
        print("You win !")


    print(stages[lives])