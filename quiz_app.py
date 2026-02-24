def quiz_game():
    print("\nWelcome to Python Quiz Game")
    print("----------------------------")

    questions = [
        {
            "question": "What is Python?",
            "options": ["A. Snake", "B. Programming Language", "C. Car", "D. Animal"],
            "answer": "B"
        },
        {
            "question": "Which keyword is used to define function in Python?",
            "options": ["A. def", "B. function", "C. define", "D. fun"],
            "answer": "A"
        },
        {
            "question": "Which symbol is used for comments in Python?",
            "options": ["A. //", "B. #", "C. **", "D. --"],
            "answer": "B"
        }
    ]

    score = 0

    for q in questions:
        print("\n" + q["question"])
        for option in q["options"]:
            print(option)

        user_answer = input("Your Answer (A/B/C/D): ").strip().upper()

        if user_answer == q["answer"]:
            print("Correct!")
            score += 1
        else:
            print("Wrong!")

    print("\nQuiz Finished!")
    print("Your Score:", score, "/", len(questions))


if __name__ == "__main__":
    quiz_game()