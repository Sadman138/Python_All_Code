from random import randint


for x in range (0,10):

 randomNumber=randint(1,10)
 n=input("Enter a number between 1 and 10: ")
 if n==randomNumber:
   print("You won the game")
 else:
   print("You lost")
