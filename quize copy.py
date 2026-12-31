
questions = {

    "python": [

        {
            "question": "Which keyword is used to define a function in Python?",
            "options": ["function", "def", "fun", "define"],
            "answer": "def",
            "difficulty": "easy"
        },

        {
            "question": "Which data type is used to store True or False?",
            "options": ["int", "string", "bool", "float"],
            "answer": "bool",
            "difficulty": "medium"
        },

        {
            "question": "Which function is used to get the length of a list?",
            "options": ["size()", "length()", "len()", "count()"],
            "answer": "len()",
            "difficulty": "hard"
        }
    ],


    "cpp": [

        {
            "question": "Which symbol is used to end a statement in C++?",
            "options": [".", ";", ":", ","],
            "answer": ";",
            "difficulty": "easy"
        },

        {
            "question": "Which container is used to store dynamic arrays in C++?",
            "options": ["vector", "array", "stack", "queue"],
            "answer": "vector",
            "difficulty": "medium"
        },

        {
            "question": "Which concept allows the same function name with different parameters?",
            "options": [
                "Inheritance",
                "Encapsulation",
                "Function Overloading",
                "Abstraction"
            ],
            "answer": "Function Overloading",
            "difficulty": "hard"
        }
    ],


    "java": [

        {
            "question": "Which keyword is used to create an object in Java?",
            "options": ["new", "create", "object", "class"],
            "answer": "new",
            "difficulty": "easy"
        },

        {
            "question": "Which keyword is used for inheritance in Java?",
            "options": ["inherit", "extends", "implements", "super"],
            "answer": "extends",
            "difficulty": "medium"
        },

        {
            "question": "Which feature allows multiple methods with the same name?",
            "options": [
                "Inheritance",
                "Overloading",
                "Encapsulation",
                "Interface"
            ],
            "answer": "Overloading",
            "difficulty": "hard"
        }
    ],


    "dbms": [

        {
            "question": "What does DBMS stand for?",
            "options": [
                "Database Management System",
                "Data Basic Management System",
                "Database Making System",
                "Data Management Software"
            ],
            "answer": "Database Management System",
            "difficulty": "easy"
        },

        {
            "question": "Which command is used to retrieve data from a database?",
            "options": ["GET", "SELECT", "FETCH", "SHOW"],
            "answer": "SELECT",
            "difficulty": "medium"
        },

        {
            "question": "Which normal form removes partial dependency?",
            "options": ["1NF", "2NF", "3NF", "BCNF"],
            "answer": "2NF",
            "difficulty": "hard"
        }
    ],


    "dsa": [

        {
            "question": "Which data structure follows FIFO?",
            "options": ["Stack", "Queue", "Tree", "Graph"],
            "answer": "Queue",
            "difficulty": "easy"
        },

        {
            "question": "Which data structure follows LIFO?",
            "options": ["Queue", "Array", "Stack", "Tree"],
            "answer": "Stack",
            "difficulty": "medium"
        },

        {
            "question": "What is the average time complexity of binary search?",
            "options": ["O(n)", "O(log n)", "O(n²)", "O(1)"],
            "answer": "O(log n)",
            "difficulty": "hard"
        }
    ]
}


# Function 1: Show Question
def show_question(question, number):

    print("\nQuestion", number)
    print(question["question"])

    for i, option in enumerate(question["options"], start=1):
        print(i, ".", option)


# Function 2: Check Answer
def check_answer(question, answer):

    if question["options"][answer - 1] == question["answer"]:
        return True
    else:
        return False


# Function 3: Calculate Percentage
def calculate_percentage(score, total):

    percentage = (score / total) * 100

    return percentage


# Heading
print("================================")
print("      QUIZ MANAGEMENT SYSTEM")
print("================================")


# Category Selection
print("\nChoose Quiz Category:")

print("1. Python")
print("2. C++")
print("3. Java")
print("4. DBMS")
print("5. DSA")

try:
    choice = int(input("\nEnter your choice (1-5): "))

except ValueError:
    print("Please enter a valid number!")
    exit()


if choice == 1:
    category = "python"

elif choice == 2:
    category = "cpp"

elif choice == 3:
    category = "java"

elif choice == 4:
    category = "dbms"

elif choice == 5:
    category = "dsa"

else:
    print("Invalid category!")
    exit()


print("\nYou selected:", category.upper())


# Difficulty Selection
print("\nChoose Difficulty:")

print("1. Easy")
print("2. Medium")
print("3. Hard")

try:
    difficulty_choice = int(
        input("\nEnter difficulty (1-3): ")
    )

except ValueError:
    print("Please enter a valid number!")
    exit()


if difficulty_choice == 1:
    difficulty = "easy"

elif difficulty_choice == 2:
    difficulty = "medium"

elif difficulty_choice == 3:
    difficulty = "hard"

else:
    print("Invalid difficulty!")
    exit()


print("\nDifficulty:", difficulty.upper())


# Filter Questions According to Difficulty
selected_questions = []

for question in questions[category]:

    if question["difficulty"] == difficulty:

        selected_questions.append(question)


# Check if questions are available
if len(selected_questions) == 0:

    print("No questions available for this category and difficulty.")

    exit()


# Start Quiz
score = 0
for i, question in enumerate(selected_questions, start=1):

    show_question(question, i)

    try:
        answer = int(input("Enter your answer (1-4): "))

        if answer < 1 or answer > 4:
            print("Please enter a number between 1 and 4.")
            continue

    except ValueError:
        print("Please enter a number between 1 and 4.")
        continue

    if check_answer(question, answer):

        print("Correct! ✓")
        score += 1

    else:

        print("Wrong! ✗")
        print("Correct answer:", question["answer"])



# Calculate Result
percentage = calculate_percentage(
    score,
    len(selected_questions)
)


# Result
print("\n================================")
print("           QUIZ RESULT")
print("================================")

print("Category:", category.upper())
print("Difficulty:", difficulty.upper())

print("Total Questions:", len(selected_questions))

print("Correct Answers:", score)

print(
    "Wrong Answers:",
    len(selected_questions) - score
)

print("Percentage:", percentage, "%")

# Save result to file

with open("results.txt", "a") as file:

    file.write("Quiz Result\n")
    file.write("-------------------------\n")
    file.write("Category: " + category.upper() + "\n")
    file.write("Difficulty: " + difficulty.upper() + "\n")
    file.write("Total Questions: " + str(len(selected_questions)) + "\n")
    file.write("Correct Answers: " + str(score) + "\n")
    file.write("Wrong Answers: " + str(len(selected_questions) - score) + "\n")
    file.write("Percentage: " + str(percentage) + "%\n")
    file.write("-------------------------\n\n")

print("\nResult saved successfully!")


# Performance
if percentage >= 80:

    print("Excellent performance!")

elif percentage >= 60:

    print("Good performance!")

elif percentage >= 40:

    print("You passed!")

else:

    print("You need more practice.")