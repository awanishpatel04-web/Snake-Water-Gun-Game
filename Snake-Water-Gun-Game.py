import random

'''
1 for snake
-1 for water
0 for gun
'''

computer = random.choice([1, -1, 0])
youstr = input("Enter your choice: ")
youdict = {"s" : 1, "w" : -1, "g" : 0}
reversedict ={1 : "s", -1 :"w", 0 :"g"}

if youstr not in youdict:
    print("Invalid choice! Please enter s, w, or g.")
    exit()

you = youdict[youstr]

print(f"you choose {reversedict[you]}\n computer choose {reversedict[computer]}")
if(computer == you):
    print("it's draw")
else:
    if(computer == -1 and you == 1):
        print("you win!")
    elif(computer == 0 and you == 1):
        print("you lose!")
    elif(computer == 1 and you == -1):
        print("you lose!")
    elif(computer == 1 and you == 0):
        print("you win!")
    elif(computer == 0 and you == -1):
        print("you win!")

    elif(computer == -1 and you == 0):
        print("you lose!")
    else:
        print("something wwrong!")

   