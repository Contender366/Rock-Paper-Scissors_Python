import random
choices = ["rock", "paper", "scissors"]
def validate_input():
    user = input()
    if user == "!exit":
        print('Bye')
        exit()
    if user not in choices:
        print("Invalid input")
        validate_input()
    else:
        play(user)
def play(user):
    computer = random.choice(choices)
    if user == computer:
        print(f'there is a draw ({computer})')
    elif user == 'rock':
        if computer == 'paper':
            print(f'Sorry, but the computer chose {computer}')
        if computer == 'scissors':
            print(f'Well done. The computer chose {computer} and failed')
    elif user == 'paper':
        if computer == 'rock':
            print(f'Well done. The computer chose {computer} and failed')
        if computer == 'scissors':
            print(f'Sorry, but the computer chose {computer}')
    elif user == 'scissors':
        if computer == 'paper':
            print(f'Well done. The computer chose {computer} and failed')
        if computer == 'rock':
            print(f'Sorry, but the computer chose {computer}')
    validate_input()
validate_input()