import random # this is a module, and this one is built-in, you can get other modules from others

#r = random.randrange(-5,11) # if you don't choose a first number and just have a single, the second number is not included!
# rint(r)

#r = random.randrange(11) - STARTS at 0, then goes up to 11 (non-inclusive)

#r = random.randint(-5,11) # randint will INCLUDE the second number
# print(r)

top_of_range = input('Type a number: ')

if top_of_range.isdigit(): # checks with isdigit method, returns True if number
    top_of_range = int(top_of_range) # changes their answer from string to an int

    if top_of_range <= 0: # we are keeping them within guidelines
        print('Please type a number larger than 0 next time')
        quit()

else:
    print('Please type a number next time.')
    quit()

random_number = random.randint(0, top_of_range) # to use randint you need both the bottom and top range, unlike randrange.
guesses = 0

# We want to keep telling them to guess the number

while True: # whatever condition is set after this, we continue the program loop
    guesses += 1 # increment, 1st time run it will start at 1
    user_guess = input('Make a guess: ')
    if user_guess.isdigit(): # checks with isdigit method, returns True if number
        user_guess = int(user_guess)
    else:
        print('Please type a number next time.')
        continue # keyword that brings back to the top of the loop

    if user_guess == random_number:
        print('You guessed the number!')
        break
    elif user_guess > random_number:
        print('You were above the number')
    else:
        print('You were below the number')
        # print('You guessed incorrectly! Try again!')

print('You got it in', guesses, 'attempts!') # commas automatically add spaces and guesses is automatically changed to INT by the print statement, instead of wrapping it int(guesses)
