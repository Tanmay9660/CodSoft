# Rock Paper Scissor Game
import random
choices = ["rock", "paper", "scissor"]

user = input("Enter your move = rock, paper, scissor: ").lower()
computer = random.choice(choices)

print("You choose:", user)
print("Computer choose:", computer)

if user == computer:
    print("It's tie!")


elif(user=="paper" and computer=="rock") or \
    (user=="rock" and computer=="scissor") or \
    (user=="scissor" and computer=="paper"):
   print("You Win!")

else:
    print("You Loose!")