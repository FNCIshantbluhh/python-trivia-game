"""Python Pioneer: a terminal trivia game about Python fundamentals."""

QUESTIONS = [
    {
        "question": "Who created Python?",
        "options": ["A. Guido van Rossum", "B. James Gosling", "C. Dennis Ritchie", "D. Bjarne Stroustrup"],
        "answer": "A",
    },
    {
        "question": "In which year was Python first released?",
        "options": ["A. 1989", "B. 1991", "C. 1995", "D. 2000"],
        "answer": "B",
    },
    {
        "question": "Which is a common feature of Python?",
        "options": ["A. Readable syntax", "B. It only runs on one operating system", "C. It has no data types", "D. It cannot use functions"],
        "answer": "A",
    },
    {
        "question": "Which function displays text in the terminal?",
        "options": ["A. input()", "B. print()", "C. show()", "D. write_screen()"],
        "answer": "B",
    },
    {
        "question": "Which keyword starts a conditional branch?",
        "options": ["A. if", "B. loop", "C. define", "D. repeat"],
        "answer": "A",
    },
]


def play_round(name):
    """Ask every question and return the player's score."""
    score = 0  # Start each round with a fresh integer score.
    print(f"\n{name}, answer each question with A, B, C, or D.")

    for number, item in enumerate(QUESTIONS, start=1):  # Visit each question once.
        print(f"\n{number}. {item['question']}")
        for option in item["options"]:
            print(f"   {option}")

        answer = input("Your answer: ").strip().upper()
        if answer not in {"A", "B", "C", "D"}:
            print(f"Incorrect. The right answer was {item['answer']}.")
        elif answer == item["answer"]:
            print("Correct!")
            score += 1  # Add one point for a correct response.
        else:
            print(f"Incorrect. The right answer was {item['answer']}.")

    print(f"\nFinal score: {score}/{len(QUESTIONS)}")
    if score == len(QUESTIONS):
        print("Excellent job!")
    elif score >= len(QUESTIONS) // 2:
        print("Good effort!")
    else:
        print("You need more practice.")
    return score


def main():
    """Run rounds until the player chooses to stop."""
    print("Welcome to Python Pioneer Trivia!")
    print("This short quiz covers Python history, features, and basics.")
    name = input("What is your name? ").strip() or "Player"

    while True:  # A new round starts here when the player chooses yes.
        play_round(name)
        again = input("Would you like to play again? (yes/no): ").strip().lower()
        if again == "yes":
            continue
        elif again == "no":
            break
        else:
            print("I will end the game because the answer was not yes or no.")
            break

    print(f"Thanks for playing, {name}!")


if __name__ == "__main__":
    main()
