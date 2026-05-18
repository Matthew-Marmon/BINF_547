#simulates monty hall problem
# switch is 0 for never switching, 1 for always switching, 2 for random switch
# n is number of trials
#returns win ratio
#Matthew Marmon
import random
def hwbayes_montyhall(switch, n):
    #initialize variables
    correct = 0
    for i in range(n):
        #initialize doors
        door = random.randint(1,3)
        choice = random.randint(1,3)
        choices = [1,2,3]
        #remove choice from choices
        choices.remove(choice)
        #if random switch
        if switch == 2:
            rand_switch = random.randint(0,1)
        else:
            rand_switch = switch
        #if not switching
        if rand_switch == 0:
            #if not switching
            if door == choice:
                correct += 1
        else:
            #if switching
            #remove one of the wrong choices
            if door != choice:
                choices = [door, choice]
            #switch to the other door
            choice = choices[0]
            if door == choice:
                correct += 1

    return (correct/n)
