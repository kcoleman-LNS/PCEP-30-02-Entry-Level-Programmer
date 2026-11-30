import random

#r = random.randrange(-5,11) # if you don't choose a first number and just have a single
# rint(r)

#r = random.randint(-5,11) # randint will INCLUDE the second number
# print(r)

top_of_range = input('Type a number: ')

if top_of_range.isdigit(): # checks with isdigit method, returns True if number
    top_of_range = int(top_of_range)

    if top_of_range <= 0:
        print('Please type a number larger than 0 next time')
        quit()

else:
    print('Please type a number next time.')
    quit()

random_number = random.randint(0, top_of_range)
print(random_number)

# We want to keep telling them to guess the number

while True: # whatever condition is set after this, we continue the program loop
    user_guess = input('Make a guess: ')
    if user_guess.isdigit(): # checks with isdigit method, returns True if number
        user_guess = int(user_guess)
    else:
        print('Please type a number next time.')
        continue # keyword that brings back to the top of the loop