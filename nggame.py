import random

def get_int(prompt: str) -> int: #function to get the number from user
    while True:
        value = int(input(prompt))
        try:
            return value
        except ValueError:
            print("Invalid input. Please enter an integer.") 

def play() -> None:
    number = random.randint(1,100)
    attempts = 0
    
    print("NUMBER GUESSING GAME \n\n")
    print("Select the difficulty level \n")
    print(" 1. Easy \n 2. Medium \n 3. Hard \n")
    level = get_int("Enter your choice (1/2/3): ")
    if level == 1:
        max_attempts = 15
    elif level == 2:
        max_attempts = 10
    elif level == 3:
        max_attempts = 5
    else:
        print("Invalid choice. Defaulting to Medium level.\n")
        max_attempts = 10
    print("I'm thinking of a number between 1 and 100.\n")
    print(f"You have {max_attempts} attempts.\n")
    
    while attempts < max_attempts:
        guess = get_int("Make a guess: ")
        attempts += 1
        
        if guess<1 or guess>100:
            print("Out of bound value. You lose an attempt.\n")
            
        if guess < number:
            print("Too low.\n")
        elif guess > number:
            print("Too high.\n")
        else:
            print(f"You got it! The answer was {number}.\n")
            return
        
    if(attempts == max_attempts):
        print(f"You've run out of attempts. The number was {number}.\n")
        
def main() -> None:
        play()
        again = input("Play again? (y/n): ").strip().lower()
        if again == "y":
            main()
        else:
            print("\n\nThanks for playing!!!\n")

if __name__ == "__main__":
        main()
    