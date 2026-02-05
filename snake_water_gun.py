import random

choices = ["snake", "water", "gun"]

user = input("Enter snake / water / gun: ").lower()
computer = random.choice(choices)

print("Computer chose:", computer)

if user == computer:
    print("It's a tie!")
elif (user == "snake" and computer == "water") or \
     (user == "water" and computer == "gun") or \
     (user == "gun" and computer == "snake"):
    print("You win!")
else:
    print("Computer wins!")
