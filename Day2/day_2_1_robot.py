# Naive: Looped linked list, take a step, check if where we at matches, step again, track count

# Non-naive: Distance is a known quantity
# dict: letter to waypoint number
# r:1, o:2, y:3 g: 4, etc
# go from r to y: lookup both, do maths at it
# edge cases: Loop back: if number is negative, abs diff it and list length 
# edge cases: wp to wp if diff 0, instead list length

possible_waypoints = 'roygbv'


def calc_waypoint_length():
    program_string = load_waypoint_program()
    waypoint_dict = build_waypoint_dict()

    # Get current program loc and next, check distance, then current = next, next = next +1
    total_distance = 0
    for index, waypoint in enumerate(program_string):
        if index == len(program_string)-1:
            # no step from the last waypoint
            break
        # End loc - start loc
        steps = waypoint_dict[program_string[index+1]] - waypoint_dict[waypoint]

        # Catch edge cases, this could just be one if statement if steps < 1, but cleaner this way
        if steps == 0:
            # full loop
            steps = len(waypoint_dict)
        elif steps < 0:
            # partial loop
            steps = len(waypoint_dict) - denegative(steps)
            
        total_distance += steps
    print('Total distance for program: ' + str(total_distance))

# Simple function to make a negative number positive
def denegative(number)->int:
    string_number = str(number)
    string_number = string_number[1:]
    return int(string_number)

def build_waypoint_dict()->dict:
    waypoint_dict = {}
    for index, waypoint in enumerate(possible_waypoints):
        waypoint_dict[waypoint] = index + 1
    return waypoint_dict

def load_waypoint_program()->str:
    part_1_input = '/home/david/code/AoC26/Day2/input_1.txt'
    program_string = ''
    with open(part_1_input, 'r') as file:
        # This feels slightly hacky
        for line in file:
            program_string = line
    # Add starting point
    return 'r' + program_string


calc_waypoint_length()



