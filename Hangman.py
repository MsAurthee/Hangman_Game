word = "Bakayaro"
chances = 5
GuessAdd = []
done = False

while not done:

    for letter in word:
        if letter.lower() in GuessAdd:
            print(letter, end=" ")
        else:
            print("-", end=" ")
    print()  # new line

    # Take user input
    myguess = input(f"Enter your guess (chances left: {chances}): ").lower()

    # Prevent duplicate guesses
    if myguess in GuessAdd:
        print("You already guessed that letter. Try again.")
        continue

    GuessAdd.append(myguess)


    if myguess not in word.lower():
        chances -= 1
        if chances == 0:
            break


    done = True
    for letter in word:
        if letter.lower() not in GuessAdd:
            done = False

if done:
    print(f"🎉 YES!! You won the game! The word is '{word}'.")
else:
    print(f"😢 You lost the game. The word was '{word}'.")

