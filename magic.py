import random

question = input ("The magic 8 ball is ready to receive your question! Type it here: ")
num = (1, 9)
answers = ["Yes - definitely.",
		   "It is decidedly so.",
		   "Without a doubt.",
		   "Reply hazy, try again",
		   "Ask again later",
		   "Better not tell you now.",
		   "My sources say no.",
		   "Outlook not so good.",
		   "Very doubtful.",
		   "The irony is not lost on you.",
		   "Never ask again."]
if question.strip == "":
	print ("Error. No input question.")
elif question.strip().isdigit():
	error = input ("Do you have no questions then? ")
# error_answers = ["Yes", "No"]
# if error_answers == "No":
	
# elif error_answers == "Yes":
# 	quest_ion = input ("Cool! Then try again here: ")
else:
	response = random.choice (answers)
	print (response)