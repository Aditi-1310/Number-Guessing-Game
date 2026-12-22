import random
best_score = 0

while True :
    guess = random.randint(1,10)
    tries = 0
    while tries < 5 :
        res = int(input("Guess the number : "))
        tries += 1

        if res == guess:
            print(f"YOU WIN ! Your guess is correct in {tries} tries.")

            if best_score == 0 or tries < best_score:
                best_score = tries
            print(f"Your best score is {best_score}")

            break 

        elif res > guess :
            print("go little lower")

        else :                         #  res < guess
            print("go little higher")

    while True:
        play = input("want to play again? (y/n) : ").lower()
        
        if play == "y":
            break

        elif play == "n":
            print("Thanks for playing")
            exit()
        
        else :
            print("invalid response")


