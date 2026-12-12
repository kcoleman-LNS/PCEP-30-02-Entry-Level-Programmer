# Make it keep track of who wins: computer vs user
import random

users_wins = 0
computer_wins = 0
options = ['rock', 'paper', 'scissors']
options[0] = 'rock'
options[1] = 'paper'
options[2] = 'scissors'

print('Welcome to the Rock Paper Scissors game!')

while True:
    user_input = input('Type Rock/Paper/Scissors or Q to quit: ').lower()
    if user_input == 'q':
        break

    if user_input not in options: # checking if it's in a list rather than having multiple if checks
        continue # keep asking user for input until they put in the right thing

    #generate random number that placeholders rock/paper/scissor
    random_number = random.randint(0, 2)
    # rock: 0, paper: 1, scissors: 2
    # instead of multiple statements, we are going to assign using a list
    computer_pick = options[random_number]
    print('Computer picked', computer_pick + '.') # plus instead of comma so it doesn't add a space

    if user_input == 'rock' and computer_pick == 'scissors':
        print('You win!')
        users_wins += 1
        continue
    elif user_input == 'scissors' and computer_pick == 'paper':
        print('You win!')
        users_wins += 1
        continue
    elif user_input == 'paper' and computer_pick == 'rock':
        print('You win!')
        users_wins += 1
        continue

    else:
        print('You lose!')
        computer_wins += 1
        continue

print('You won', users_wins, 'times.')
print('Computer won', computer_wins, 'times.')
print('Goodbye!')

