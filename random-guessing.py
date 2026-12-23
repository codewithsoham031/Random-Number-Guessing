#================================================================
#---------------- 1.RANDOM NUMBER GUESSING -----------------
#================================================================


import random

target = random.randint(1, 30)
print("Let's Start The Game")
while True:
    
    userchoice = input("Guess The Number or Quit :")
    if(userchoice == "Quit") or (userchoice == "quit"):
        break
    userchoice = int(userchoice)

    if(userchoice == target):
        print("\n")
        print("Well Done : You Guess Correct Number")
        break

    elif(userchoice < target):
        print("Number Is Too Small.. Guess The Bigger Number..")

    else:
        print("Number Is Too Big.. Guess The Smaller Number..")

print("---- Thank You !! GAME OVER ------")