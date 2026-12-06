import csv
stages = []
'''TO DO:
    -Normalise view_stages output
    -stages_writecsv'''


'''This function reads the CSV file contaning the stage details and fills a list with
them. Each stage is added as a list containing name, capacity and location.'''

def stages_readcsv():
    with open('stages_sample.csv') as stages_csv:
        stages_reader = csv.reader(stages_csv) # Uses the csv module to read csv file.
        # This skips the first line, so the column names are not iterated through
        next(stages_reader) 
        for line in stages_reader:
            stages.append(line) 
        return True

'''Function to add a new stage to the global list of stages. Function takes
details of the stage as arguments and returns a truth value if successful.
error messages to be returned otherwise.'''

def add_stage(name, capacity: int, location):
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
    return new_stage in stages # Returns True 


def delete_stage(name):
    try:
        # Standardise input to match those stored in main list.
        cleaned_name = name.strip().casefold()
    except:
        return "\nStage not found."
    for stage in stages:
        if stage[0].strip().casefold() == cleaned_name:
            stages.remove(stage)
            return "Stage deleted."
    return "\nStage not found."        
    
    

def view_stage(name):
    try:
        # Standardise input to match those stored in main list.
        cleaned_name = name.strip().casefold()
    except:
        return "\nStage not found."
    for stage in stages:
        if stage[0].strip().casefold() == cleaned_name:
            for details in stage:
                print(details)
            return True
    return "\nStage not found." 

def update_stage(name,updated_field,new_value):
    pass

def stage_main():
    # Make sure stage capacity is sent as integer
    pass

def stage_menu(choice):
    pass
