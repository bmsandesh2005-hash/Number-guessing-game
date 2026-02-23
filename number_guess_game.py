num = 1
print("welcome to the number guessing game, you have 10 attempts")
print("The secret number is between 1 to 99")
secret_number=45
attempts=10
is_guess_correct=False
while num <= 10:
    print(f"you have {attempts} attempts left")
    user_number=int(input("Enter the number"))
    if user_number == secret_number:
        print("congrats ,you guessed correctly")
        is_guess_correct=True
        break
    else:
        if user_number < secret_number:
            higher_or_lower = "higher"
        else:
            higher_or_lower = "lower"
        print(f"your guess is wrong, try {higher_or_lower} number")


        num += 1
        attempts -= 1
if not is_guess_correct:
    print("Bad luck!! you exhausted all your attempts and couldn't guess the number.")
print(f"The secret number is {secret_number}.game over")