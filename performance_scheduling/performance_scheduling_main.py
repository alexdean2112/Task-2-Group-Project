from performance_scheduling_functions import (
    assign_performer,
    view_schedule
)

def performance_scheduling_main():
    while True:
        try:
            choice = int(input( "\n*****************************************"
                                "\n\nPlease choose an option:\n1. Assign a per"
                                "former to a stage.\n2. View performance schedule"
                                "\n0. Return to main menu: \n\n"))
        except:
            choice = int(input("\nPlease enter a valid number: "))
        
        if choice > 2 or choice < 0:
            choice = int(input("Please enter a number corresponding to an above option: "))
        
        if choice == 1:
            stage = input("Please enter the namne of the stage you would like to assign: ")
            performer = input("Please enter the name of the name of the performer you would like to assign: ")
            start = int(input("Please enter the start time of the set (eg. 1800): "))
            end = int(input("Please enter the end time of the set (eg. 1800): "))
            print(assign_performer(stage,performer,start,end))
            
        if choice == 2:
            view_schedule()
            
        if choice == 0: break
            
performance_scheduling_main()