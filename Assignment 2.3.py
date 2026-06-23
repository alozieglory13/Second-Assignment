
questions = [
    ("What is 2 + 2?", "4", "Easy", 1),
    ("What is the capital of Nigeria?", "abuja", "Easy", 1),
    ("What color is the sky?", "blue", "Easy", 1),
    ("What is 5 x 3?", "15", "Easy", 1),
    ("What is the opposite of hot?", "cold", "Easy", 1),

    ("What is 12 x 12?", "144", "Medium", 2),
    ("Who is the president of Nigeria?", "buhari", "Medium", 2),
    ("What is H2O?", "water", "Medium", 2),
    ("What planet do we live on?", "earth", "Medium", 2),
    ("What is 50 + 25?", "75", "Medium", 2),

    ("What is the square root of 81?", "9", "Hard", 3),
    ("What is 15 x 15?", "225", "Hard", 3),
    ("What is the chemical symbol for Gold?", "au", "Hard", 3),
    ("Who discovered gravity?", "newton", "Hard", 3),
    ("What is 1000 / 25?", "40", "Hard", 3)
]

def run_quiz(level):
    score = 0
    total_points = 0

    print("\n===== QUIZ STARTED =====")
    print("Level:", level)

    for q in questions:
        question = q[0]
        answer = q[1]
        difficulty = q[2]
        points = q[3]

        # filter by level
        if difficulty == level:
            print("\n" + question)
            user_answer = input("Your answer: ").lower()

            total_points += points

            if user_answer == answer:
                print("Correct!")
                score += points
            else:
                print("Wrong! Correct answer is:", answer)


    print("\n===== RESULTS =====")
    print("Score:", score)
    print("Total Possible Points:", total_points)

    if total_points == 0:
        print("No questions in this level.")
        return

    percent = (score / total_points) * 100
    print("Percentage:", percent, "%")

    if percent >= 80:
        print("Excellent performance 🌟")
    elif percent >= 60:
        print("Good job 👍")
    elif percent >= 40:
        print("Fair attempt 🙂")
    else:
        print("Keep practicing 📚")


print("WELCOME TO THE QUIZ GAME 🎮")

level = input("Choose level (Easy / Medium / Hard): ").capitalize()

run_quiz(level)