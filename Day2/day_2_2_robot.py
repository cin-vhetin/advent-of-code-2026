# So this one, we'll basically need to stack the input, and order it so it's always the longest step
# So order input, all letters will be together because that's always biggest step
# Starting point here matters, if it's r, want all r letters first
# followed by whatever is next in order, backwards
# Starting point R, burn through all Rs (however many of them there are)
# Next option should be v (letter before R)
# burn those
# next option must then be b, etc
# So this is just an ordering problem? Once the program is rewritten, it could be passed into existing code
# Could also probably deeply simplify it

# Know we're starting at a red waypoint, so we want all the Rs first
# Then all the vs, bs, gs, ys, os
# New logic
# Read in char by char, put into dict with count
# Every N of characters, except the last one, the steps will be len(waypoint) * N-1
# Final character jump will be 1 less (kinda cheating) or whatever the next set is jump diff
from collections import Counter
import pathlib


possible_waypoints = 'roygbv'
starting_waypoint = 'r'


def calc_waypoint_length():
    waypoints = load_waypoint_program_as_counter()
    waypoint_dict = build_waypoint_dict()
    # Starting at R, so find all Rs- but let's not hardcode that
    total_steps = 0

    current_waypoint = starting_waypoint
    for index, value in enumerate(waypoints):
        # alt could just infinite loop and reduce Counter each time we burn a stack
        # Count how many full loops, ignoring final waypoint, beause it jumps differently
        # Need catch if only one
        steps_for_stack = 0
        if waypoints[current_waypoint] > 1:
            # Also the maths is just wrong
            steps_for_stack = (waypoints[current_waypoint]-1) * (len(possible_waypoints))

        # calc jump from last waypoint to next
        # Could just assume that the prevuous exists, but where's fun in that?
        # Ideally next waypoint is the previous one in the order
        # Waypoint dict is offset by 1
        # temp set to current waypoint ID
        next_waypoint_id = waypoint_dict[current_waypoint] - 2
        # Using the ID of the current waypoint (0-5), step back 1, get that letter, check if 
        # our overall dict has any entries for it
        if next_waypoint_id < 0:
            # Hacky, but I'm 5 days behind
            next_waypoint_id = len(waypoint_dict) - denegative(next_waypoint_id)

    
        while waypoints[possible_waypoints[next_waypoint_id]] == 0:
            next_waypoint_id = next_waypoint_id-1
        

        # In practice expect this to be one letter less than current
        next_waypoint_char = possible_waypoints[next_waypoint_id]

        # Know what our current char is, know next char, calc jump
        # If last set, don't calc jump
        if index != (len(waypoints)-1):
            steps_to_next_wp_set = waypoint_dict[next_waypoint_char] - waypoint_dict[current_waypoint]
            if steps_to_next_wp_set < 0:
                # partial loop
                steps_to_next_wp_set = len(waypoint_dict) - denegative(steps_to_next_wp_set)
                
            steps_for_stack += steps_to_next_wp_set

        total_steps += steps_for_stack
        current_waypoint=next_waypoint_char

        ## catch end state where current stack of endpoints is only 1

    print('Total steps: ' + str(total_steps))
    

# Simple function to make a negative number positive
def denegative(number)->int:
    string_number = str(number)
    string_number = string_number[1:]
    return int(string_number)

# not needed?
def build_waypoint_dict()->dict:
    waypoint_dict = {}
    for index, waypoint in enumerate(possible_waypoints):
        waypoint_dict[waypoint] = index + 1
    return waypoint_dict

def load_waypoint_program_as_counter()->Counter:
    part_1_input = str(pathlib.Path(__file__).parent.resolve()) + '/input_1.txt'
    waypoints = Counter()
    with open(part_1_input, 'r') as file:
        while True:
            waypoint = file.read(1)
            if not waypoint:
                break
            waypoints[waypoint] +=1

    return waypoints


calc_waypoint_length()



