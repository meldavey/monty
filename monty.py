#
# the famous Monty Hall problem:
# there are 3 doors, and a new car is hidden behind one of them
# contestant selects one of the 3 doors
# Monty opens one of the remaining two doors, showing no car
# contentant is allowed to switch doors or stay with their original choice
# if they switch, their odds of winning are 2/3 (which is not obvious)
# if they don't switch, their odds are 1/3
#

import numpy as np

np.random.seed(1134)

num = 10000
correct_noswitch = 0
correct_switch = 0
verbose = 0

for i in range(num):
    car_door = np.random.randint(0, 3)
    guess = np.random.randint(0, 3)

    # if contestant does not switch, see if they were right
    if car_door == guess:
        correct_noswitch += 1

    # Monty reveals a door that does not have a car
    # Monty has one or two choices
    if car_door == guess:
        num_choices = 2
    else:
        num_choices = 1
    reveal = np.random.randint(0, num_choices)

    # awkward code here - Monty has selected a random door, now we need to reveal that door
    pick_count = -1
    for i in range(3):
        if i != car_door and i != guess: # car not here and contestant did not pick this door
            pick_count += 1
            if pick_count == reveal:
                reveal_door = i
                break

    # contestant now switches to the other door
    new_guess = -1
    for i in range(3):
        if i != guess and i != reveal_door:
            new_guess = i
            break

    if car_door == new_guess:
        correct_switch += 1

    if verbose > 0:
        print('car_door: %d guess: %d reveal: %d new_guess: %d' % (car_door, guess, reveal_door, new_guess))

percent_noswitch = correct_noswitch/num*100.0
percent_switch = correct_switch/num*100.0
print('correct no switch: %.2f%% switch: %.2f%%' % (percent_noswitch, percent_switch))

