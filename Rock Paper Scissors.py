import random 
user_input  = int(input("Enter your choice: Type 0 for Rock , 1 for  Paper , 2 for Scissor."))
computer_choice  = random.randint(0,2)
print("Computer Chose:")
print(computer_choice)
user_choice = input("Enter your choice (rock, paper, or scissors): ")
computer_choice = "rock"  #

if computer_choice == user_choice:
    print("It's a tie!")

if computer_choice == user_choice:
    print("It's a draw.")
elif computer_choice > user_choice:
    print("You Lose.")
elif user_choice > computer_choice:
    print("You win.")
elif computer_choice == 0 and user_choice == 2:
    print("You lose.")
elif user_choice == 0 and computer_choice == 2:
    print("You win.")