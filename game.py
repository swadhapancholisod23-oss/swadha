
#python number guessing game
import random 

lowest_numb = 1
highest_numb = 10

answer = random.randint(lowest_numb, highest_numb)
guesses = 0
is_running = True

print ("How Many Fingers am I Holding Up?")
#print (f"select a number between {lowest_numb} and {highest_numb}")

while is_running:
    guess = input('Enter your Guess: ')
    if guess.isdigit():
        guess = int(guess)
        guesses += 1
        if guess < lowest_numb or guess > highest_numb:
            print ("Hint: Its Human Hand/s. Guess Again!")
            print (f"Please select a number between {lowest_numb} and {highest_numb}")
        elif guess < answer:
            print ("Too Less! Guess Again")
        elif guess > answer:
            print ("Too Many! Guess Again")
        else :
            print(f"CORRECT, I was holding up {answer} fingers. ")
            print(f"Number of Gusses: {guesses}")
            is_running = False

    else:
        print("Inavlid Guess")
        print (f"Please select a number between {lowest_numb} and {highest_numb}")



