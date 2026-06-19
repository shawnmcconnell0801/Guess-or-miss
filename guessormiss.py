import random
num = random.randint(1,100)
print("Welcome to Guess or Miss!")
print("You have 5 attempts to guess the number.")
for attempt in range(1,6):
    print(f"Attempt no. {attempt}/5")
    guess=int(input("Enter your guess: "))
    if guess>num:
        if attempt < 5:
            print("Your guess is too high!")
            print(f"You have {5 - attempt} attempts left.")
    elif guess<num:
        if attempt < 5:
            print("Your guess is too low!")
            print(f"You have {5 - attempt} attempts left.")
    else:
            print("YAY! You got it right!")
            break
else:
    print("Hard luck! The number was", num)
    
    
