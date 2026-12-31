# quiz game 

questions = ("1. How many cards are in an standard deck of cards?",
						"2. Who is considered the Father of Special Relativity?",
						"3. In what year was the first IPhone released?",
						"4. In the game GTAVI, what city is Los Santos based on?",
						"5. In what year did WW1 breakout?")
						
options = (("A. 69", "B. 67", "C. 52", "D. 100"),
					("A. Steve Rogers", "B. Albert Einstein", "C. Tony Stark", "D. Louis de Broglie"),
					("A. 2007", "B. 2006", "C. 1995", "D. 2012"),
					("A. Sydney, Australia", "B. Los Angeles, California", "C. Las Vegas, Nevada", "D. Miami, Florida"),
					("A. 1913", "B. 1899", "C. 1777", "D. 1914"))

answers = ("C", "B", "A", "B", "D")
guesses=[]
score = 0
question_num = 0 # refers to the index (0-based, where 0 is the first question) of the questions and options tuple (the first question and its options are at index 0, the second question and its options are at index 1, etc.)

import time

print("----------------Welcome to the Golden Trivia!----------------")
time.sleep(2)
print("You will be tested on general knowledge")
time.sleep(2)
print("Goodluck and happy new years!")

print("3")
time.sleep(1)
print("2")
time.sleep(1)
print("1")
time.sleep(1)

for question in questions:
	print("------------------------------------------------------------")
	print(question)
	for option in options[question_num]: # accessing index of options
		print(option)
	guess = input("A, B, C, D: ").strip().upper()
	
	while guess not in ["A", "B", "C", "D"]:
		print("Please select one of the options.")
		guess = input("A, B, C, D: ").strip().upper() # exit strategy prompt user to select one of the options
	
	guesses.append(guess) # add to list 
	
	if guess == answers[question_num]:
		score += 1
		print("Correct!")
	else:
		print("Incorrect!")
		print(f"The correct answer is {answers[question_num]}.")
	question_num += 1
	
print("------------------------------------------------------------")
print("-----------------------Trivia Results-----------------------")
print("------------------------------------------------------------")
time.sleep(2)
print(f"{'Questions:':<10}", end="")
for question_number in range(1, len(questions) + 1):
	print(f"{question_number:>4}", end="")
print()

print(f"{'Answers:':<10}", end="")
for answer in answers:
	print(f"{answer:>4}", end="")
print()

print(f"{'Guesses:':<10}", end="")
for guess in guesses:
	print(f"{guess:>4}", end="")
print()

print(f"Your final score is {score}/{len(questions)}!")