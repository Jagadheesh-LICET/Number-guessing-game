import random
count=1
secret=random.randint(1,100)
guess=int(input("Enter any number from 1 to 100:"))
print("Your guess:",guess)
while guess!=secret:
    if(guess>secret):
        print("Go Lower")
    else:
        print("Go Higher")
    guess=int(input("Guess Again:")) 
    count=count+1
print("Congratulations, your guess was correct! Tries:", count)

