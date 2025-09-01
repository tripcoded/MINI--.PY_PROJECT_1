'''
A python program which can 
play snake water gun game with  user(it is simillar to rock paper secisiors)

'''

'''
1 for Snake 
-1 for water
0 for gun

'''
import random
computer =random.choice([1,-1,0]) # to genrate random no.
print("Welcome to Snake Water Gun game")
print("s for SNAKE \nw for WATER \ng for GUN")
you = input("Enter your choice:")
you = you.lower()
youDict ={  # this dictionary is used to  convert user input to no.
    "s":1,
    "w": -1,
    "g":0
}
reverseDict ={   # used to print the name instead of no.
    1 :"Snake",
    -1 :"Water",
    0 :"Gun"
}
if you not in youDict:
    print("Invalid input") # Runs when user input is invalid
    exit()
younum = youDict[you] # converts user input to no.
print(f"you chose {reverseDict[younum]}\ncomputer chose {reverseDict[computer]}")
if (computer == younum):
    print("It's a tie")
elif(computer == -1 and younum == 1):
    print("You win")
elif(computer == -1 and younum == 0):
    print("Computer win")
elif(computer == 1 and younum == -1):
    print("Computer win")
elif(computer == 1 and younum == 0):
    print("You win")
elif(computer == 0 and younum == 1):
    print("Computer win")
elif(computer == 0 and younum == -1):
    print("You win")
else:
    print("Something went wrong")