import random
import os

os.system("clear")
num=random.randint(1,100)
attempt=10
correct=1
guess=()
print("Welcome to PyGuess, Guess the number 1-100, you have 10 tries.")

while attempt>0 and correct==1:
    attempt=attempt-1
    guess=int(input("Your guess:"))
    os.system("clear")
    if guess==num:
        correct=0
    elif guess>num:
        print("Guess too big, try again!")
    else:
        print("Guess too small, try again!")
else:
    if correct==1:
        print("Ran out of tries, the number was", num)
    else:
        os.system("clear")
        print("correct! you had", attempt, "tries to spare.")