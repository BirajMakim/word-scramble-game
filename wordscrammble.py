import random


def score(n):
    if n == 1:
        return 10
    elif n == 2:
        return 6
    elif n == 3:
        return 4
    elif n == 4:
        return 2
    elif n == 5:
        return 1

def shuffle(word):
    letters = list(word)
    random.shuffle(letters)
    return "".join(letters)

def no_hint(word):
    user_guess = input("Guess the Original Word: ").strip()

    if user_guess.lower() == word.lower():
        print(f"{user_guess} is Correct Word, Congrats You guessed correctly")
        return True

    else:

        print(f" {user_guess} is incorrect Word. Try Again")

        return False


def main():
    total_score = 0
    high_score = 0

    # words = ["car", "cat", "man", "hero", "waterfall", "python", "java", "frontend", "chatgpt"]
    try:
        with open("words.txt", "r") as f:
            words = f.read().splitlines()
            # print(words)
    except FileNotFoundError:
        print("The file name does not exits")

        exit()
    if not words:
        print("The file doesnt contain any things")
        exit()

    try:
        with open("highscore.txt", "r") as f:
            high_score = int(f.read())

    except (ValueError, FileNotFoundError):
        print("The file contain name invalid value and file does not exits")

    for round_number in range(min(len(words), 5)):
        original_word = random.choice(words)
        words.remove(original_word)

        scrambled_word = shuffle(original_word)
        # print(scrambled_word)

        while scrambled_word == original_word:
            scrambled_word = shuffle(original_word)
        print(scrambled_word)

        attempts = 0

        while True:
            hint_answer = input("Do you want a hint?. Yes/No ").lower().strip()
            if hint_answer == "yes" or hint_answer == "no":
                break

            print("Please type yes or no.")
        hint_used = hint_answer == "yes"
        if hint_used:
            first_letter = original_word[0]
            remaining_letters = "_" * (len(original_word) - 1)
            print(first_letter + remaining_letters)

        while True:
            attempts += 1

            answer = no_hint(original_word)
            if answer:
                points = score(attempts)
                if hint_used:
                    points -= 2
                if points < 0:
                    points = 0

                print(f"Your score is {points}")
                total_score += points
                break
            else:

                print(f"You Have {5 - attempts} left")
                if attempts == 5:
                    print(f"Game Over!. The correct answer was {original_word}")
                    break

    print(f"The Total point you got in 5 round is {total_score}")

    if high_score < total_score:
        with open("highscore.txt", "w") as f:
            f.write(str(total_score))
            print("New Record")
    else:
        print(f"Record stays at {high_score}")


if __name__=="__main__":
    main()