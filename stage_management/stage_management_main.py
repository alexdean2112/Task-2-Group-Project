import csv
'''TO DO:
    -Normalise view_stages output
    -stages_writecsv'''


'''This function reads the CSV file contaning the stage details and fills a list with
them. Each stage is added as a list containing name, capacity and location.'''

def stages_readcsv():
    stages = []
    with open('stages_sample.csv','r') as stages_csv:
        stages_reader = csv.reader(stages_csv) # Uses the csv module to read csv file.
        # This skips the first line, so the column names are not iterated through
        next(stages_reader) 
        for line in stages_reader:
            stages.append(line) 
        return stages

def stages_writecsv(stages):
    with open('stages_sample.csv','w',newline='') as stages_csv:
        writer = csv.writer(stages_csv)
        writer.writerow(["name","capacity","location"]) 
        writer.writerows(stages)


'''Function to add a new stage to the global list of stages. Function takes
details of the stage as arguments and returns a truth value if successful.
error messages to be returned otherwise.'''

def add_stage(name, capacity: int, location):
    stages = stages_readcsv()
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
    stages_writecsv(stages)
    return new_stage in stages # Returns True 


def delete_stage(name):
    stages = stages_readcsv()
    # Standardise input to match those stored in main list.
    cleaned_name = name.strip().casefold()
    for stage in stages:
        if stage and stage[0].strip().casefold() == cleaned_name:
            stages.remove(stage)
            stages_writecsv(stages)
            return "Stage deleted."
    return "\nStage not found."        
    
    

def view_stage(name):
    stages = stages_readcsv()
    count = 0
    try:
        # Standardise input to match those stored in main list.
        cleaned_name = name.strip().casefold()
    except:
        return "\nStage not found."
    for stage in stages:
        if stage and stage[0].strip().casefold() == cleaned_name:
            for details in stage:
                if count == 0 : print(f"\nStage name: {details}")
                if count == 1 : print(f"Stage capacity: {details}")
                if count == 2 : print(f"Stage location: {details}")
                count += 1
            return True
    return "\nStage not found." 

def update_stage(name,updated_field,new_value):
    
    stages = stages_readcsv()
    
    try:
        # Standardise input to match those stored in main list.
        cleaned_name = name.strip().casefold()
        cleaned_field = updated_field.strip().casefold()
        if cleaned_field == "capacity":
            if new_value <= 0: return "\nPlease enter a valid capacity."
    except ValueError:
        return "\n Capacity should be a number."
    except:
        return "\nStage not found."
   
    if cleaned_field == "name": index = 0
    elif cleaned_field == "capacity": index = 1
    elif cleaned_field == "location": index = 2
    else:
        return "Enter a valid field."
    for stage in stages:
        if stage and stage[0].strip().casefold() == cleaned_name:
            stage[index] = new_value
            stages_writecsv(stages)
            return "Stage updated."
    return "\nStage not found."
        
        

def stage_main():
    # Make sure stage capacity is sent as integer
    # For update_stage should be same (make sure if capacity then integer)
    while True:
        menu_choice = input("\nEnter 1 to display stage management menu."
                      "\nEnter 0 to return to main menu : ")
        if menu_choice == "0": break
        elif menu_choice == "1":
            try:
                choice = int(input("\nStage management menu.\n\n****************"
                    "\n\nPlease make a choice by typing a corresponding number and pressing enter."
                    "\nOptions:\n0. Back to main menu\n1. Add a stage\n2. Delete a stage\n3. View a stage"
                    "\n4. Update a stage\n\nChoice: "))
            except:
                choice = int(input("\nPlease enter a valid number: "))
                
            if choice > 4: 
                choice = int(input("\nPlease enter a number corresponding"
                                " to an above option: "))
            if choice  == 0: break
            
            elif choice == 1:
                print("Please enter a name, capacity and location for the new stage.")
                name = input("Name: ")
                capacity = input("Capacity: ")
                location = input("Location: ")
                while True:
                    try:
                        capacity = int(capacity)
                        break
                    except:
                        capacity = input("Capacity should be a whole number with no letters.")
                result = (add_stage(name,capacity,location))
                if result == True:
                    print("Stage added.")
                else:
                    print(result)
            elif choice == 2:
                name = input("Please enter the name of the stage you would like to delete: ")
                print(delete_stage(name))

            elif choice == 3:
                name = input("Please enter the name of the stage you would like to view: ")
                result = (view_stage(name))
                if result==True:continue
                else:
                    print(result)
                
            elif choice == 4:
                name = input("Please enter the name of the stage you would like to update: ")
                field = input("Enter the field you would like to update."
                            '\n"Capacity", "Name" or "Location": ')
                new_data = input("What would you like to replace this with? : ")
                print(update_stage(name,field,new_data))
                
            else:
                print("Please enter a whole number between 0 and 4.")
            
stage_main()
