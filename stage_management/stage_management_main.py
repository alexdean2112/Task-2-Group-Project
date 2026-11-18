stages = []

'''Function to add a new stage to the global list of stages. Function takes
details of the stage as arguments and returns a truth value if successful.
error messages to be returned otherwise.'''

def add_stage(name, capacity, location):
    try:
        # Creates local list with stage details and cleans input.
        new_stage =  [name.strip().casefold(), capacity, 
                      location.strip().casefold()]
        if capacity <= 0: return "\nPlease enter a valid capacity."
            
    except TypeError: # Used to catch mistyped capacities such as "Ten thousand"
        return "\nPlease enter a valid capacity."
    # Conditional to check for empty values 
    if any(value is None or value == "" for value in new_stage):
        return "\nNew stage cannot contain empty values."
    stages.append(new_stage) # Adds new stage to list
    return new_stage in stages # Returns 


def delete_stage(name):
    pass

def view_stage(name):
    pass

def update_stage(name):
    pass

def stage_main():
    pass

def stage_menu(choice):
    pass

stage_main()
print(add_stage("pyramid", 10000, "west field"))