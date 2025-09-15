import random

print("====== Rock, Paper and Scissor Game ======")
print("To play enter 'r' for Rock, 'p' for Paper and 's' for Scissor")
print("To exit the game enter 'e'")

while True:
    user = input("Enter your choice: ")

    if user == 'e':
        print("==You Exit==")
        break

    userdict = {'r':1, 'p':2, 's':3}
    if user not in userdict:
        print("error")
        continue

    userf = userdict[user]
    computer = random.randrange(1,4)

    if computer == 1 and userf == 2:
        print("==You win==")
    elif computer == 2 and userf == 3:
        print("==You win==")
    elif computer == 3 and userf == 1:
        print("==You win==")
    elif computer == 1 and userf == 3:
        print("==You lose==")
    elif computer == 2 and userf == 1:
        print("==You lose==")
    elif computer == 3 and userf == 2:
        print("==You lose==")
    elif computer == userf:
        print("==draw==")
