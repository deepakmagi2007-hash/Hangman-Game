import random
def play_hangman():
    words = ["python", "apple", "tiger", "flower", "mobile"]
    word = random.choice(words)
    guessed = []
    attempts = 6
    print("\n===== WELCOME TO HANGMAN GAME =====")
    print("Guess the word one letter at a time.")
    print("You have 6 chances.\n")
    while attempts > 0:
        result = ""
        for ch in word:
            if ch in guessed:
                result += ch + " "
            else:
                result += "_ "
        print("\nWord:", result)
        print("Attempts left:", attempts)
        if all(ch in guessed for ch in word):
            print("\nCongratulations! You won!")
            print("The word is:", word)
            return
        letter = input("Enter a letter: ").lower().strip()
        if len(letter) != 1 or not letter.isalpha():
            print("Enter only one alphabet letter.")
            continue
        if letter in guessed:
            print("You have already guessed this letter.")
            continue
        guessed.append(letter)
        if letter in word:
            print("Good guess! Correct letter.")
        else:
            attempts -= 1
            print("Wrong guess! Try again.")
    print("\n===== GAME OVER =====")
    print("The correct word was:", word)
play_hangman()
