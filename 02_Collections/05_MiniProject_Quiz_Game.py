# Python quiz game 

questions = ("What is her favorite colors?: ", 
            "How old is she?: ", 
            "Who's her boyfriend?: ", 
            "What grade is she study in?: ")

options = (("A. ❤️💛💚", "B. 💙💜🧡", "C. 💜💙💛", "D. 💖🌸💜"), 
          ("A. 17", "B. 16", "C. 18", "D. 19"), 
          ("A. JAME", "B. RONALDO", "C. VANNTHAM", "D. FINN"), 
          ("A. 9", "B. 11", "C. 12", "D.2"),)

answers = ("D", "A", "C", "B")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("----------------------")
    print(question)
    for option in options[question_num]:
        print(option)

    guess = input("Enter (A, B, C, D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT")
    else:
        print(f"INCORRECT")
        print(f"{answers[question_num]} is CORRECT answer")
    question_num += 1

    print("-----------------------------")
    print("             RESULT          ")
    print("-----------------------------")

    print("answers: ", end="")
    for answer in answers:
        print(answer, end=" ")
    print()

    print("guesses: ", end="")
    for guess in guesses:
        print(guess, end=" ")
    print()

score = int(score / len(questions) * 100)
if score == len(questions):
      print(f"Your score is: {score}%")
elif score >= 90:
    print("Grade: A - Amazing you got one kiss from her!")
    print(f"Your score is: {score} ♾️ 🎉!")
elif score >= 80:
    print("Grade: B - Great Job you got an Aura 💫 !")
elif score >= 70:
    print("Grade: C - Not bad chill 4ever 😗 ! ")
elif score >= 60:
    print("Grade: D - Try it more keep moving 🏃 !")
elif score >= 50:
    print("Grade: E- Keep practising 😖 !")
else:
    print("Grade: F - You got smash from her lol 💥 !")

