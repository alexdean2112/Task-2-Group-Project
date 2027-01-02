import sys
sys.path.insert(1, "../Task-2-Group-Project")
from performer_management import performer_management_functionality as pmf
from performer_management.performer_management_functionality import (
    read_csv,
    write_csv
)

def assign_performer(stage, performer, start, end):
    print("entering fuinction")
    schedule = read_csv("performance_scheduling/performance_scheduling.csv")
    stages = read_csv("stage_management/stages_sample.csv")
    performers = read_csv("performer_management/performers.csv")
    # print(stages,performers)
    stage_exists = False
    performer_exists = False
    # Check if stage and performer exist
    for item in stages:
        if item[0] == stage:
            stage_exists = True
            stage_capacity = item[1]
            stage_location = item[2]
    if stage_exists == False:
        return "Stage not found"
    for item in performers:
        if item[0] == performer:
            performer_exists = True
            performer_genre = item[1]
    if performer_exists == False:
        return "Performer not found"

    if start > 0 and start < 2359:
        pass
    else:
        return "Invalid time"
    if end > 0 and end < 2359:
        pass
    else:
        return "Invalid time"
    for item in schedule:
        if item == schedule[0]: continue # Skip over first line of csv
        if item[0] == stage:
            if start < int(item[3]) and start > int(item[2]):
                return "Scheduling clash"
            if end < int(item[3]) and end > int(item[2]):
                return "Scheduling clash"
        if item[1] == performer:
            if start < int(item[3]) and start > int(item[2]):
                return "Scheduling clash"
            if end < int(item[3]) and end > int(item[2]):
                return "Scheduling clash"
    
    data = [stage,performer,start,end,stage_capacity,stage_location,performer_genre]
    schedule.append(data)
    write_csv(schedule , "performance_scheduling/performance_scheduling.csv")
    return "Performer assigned"

def view_schedule():
    schedule = read_csv("performance_scheduling/performance_scheduling.csv")
    for line in schedule:
        print(line)




