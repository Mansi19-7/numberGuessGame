import random
secretNum = random.randint(100000,999999)
print(secretNum)
count = 0
print("******** NUMBER GUESSING GAME ********")
print("You have unlimited attempts")
while True:
    try :
        guess = int(input("Enter your 6-digit number: "))
    except ValueError:
        print("Please enter only numbers!!")
        continue
    if len(str(guess)) != 6 :
        print("Please enter exactly a 6-digit number!!")
        continue
    count += 1
    if guess == secretNum :
        print("Your guessing number is right")
        print("\nCongratulations!")
        print("\nSecret Number : ",secretNum)
        break
    elif (guess == secretNum-1) or (guess == secretNum+1) :
        print("Your are very close!!")
    elif guess > secretNum:
        print("Your guessing number is higher!!")
    elif guess < secretNum:
        print("Your guessing number is lower!!")
    print("Attempts : ",count)
print("You guess the number in ",count," attempts")

