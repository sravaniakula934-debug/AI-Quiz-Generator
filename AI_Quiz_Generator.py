# AI Quiz Generator

print("=================================")
print(" Welcome to AI Quiz Generator ")
print("=================================")

# Questions and Answers
questions = [
    ["What is Python?", "programming language"],
    ["What is AI?", "artificial intelligence"],
    ["What is ML?", "machine learning"],
    ["What does CPU stand for?", "central processing unit"],
    ["Who developed Python?", "guido van rossum"]
]

score = 0

# Loop through questions
for i in range(len(questions)):

    print("\nQuestion", i + 1)
    print(questions[i][0])

    answer = input("Your Answer: ").lower()

    # Answer validation
    if answer == questions[i][1]:
        print("Correct Answer!")
        score += 1
    else:
        print("Wrong Answer!")
        print("Correct Answer is:", questions[i][1])

# Final Score
print("\n======================")
print("Final Score:", score, "/", len(questions))
print("======================")

# Save score into text file
file = open("scores.txt", "a")

file.write("Score: ")
file.write(str(score))
file.write("/")
file.write(str(len(questions)))
file.write("\n")

file.close()

print("Score saved successfully.")