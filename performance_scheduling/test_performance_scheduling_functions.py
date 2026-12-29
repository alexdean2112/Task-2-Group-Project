import performance_scheduling.performance_scheduling_functions as ps
import pytest
import performer_management.performer_management_functionality as pmf


def test_assign_performer():
    data = pmf.read_csv("performance_scheduling/performance_scheduling.csv")
    assert ps.assign_performer("please work", "test", 1900,
                            2000) == "Performer not found"
    assert ps.assign_performer("test", "a", 1800, 1900) == "Stage not found"
    assert ps.assign_performer("please work", "a", 1900,
                            2000) == "Performer assigned"

    assert ps.assign_performer("please work", "a", 2500, 2000) == "Invalid time"
    assert ps.assign_performer("please work", "a", 2000, 2500) == "Invalid time"
    assert ps.assign_performer("please work", "a", -2000, 2100) == "Invalid time"
    assert ps.assign_performer("please work", "a", 1900, -2000) == "Invalid time"

    
    assert ps.assign_performer("Headliner Arena","a",2030,2200) == "Scheduling clash"
    assert ps.assign_performer("Headliner Arena","a",1930,2100) == "Scheduling clash"
    
    assert ps.assign_performer("please work", "j", 1730,1830) == "Scheduling clash"
    assert ps.assign_performer("please work", "j", 1500,1730) == "Scheduling clash"
    
    pmf.write_csv(data,"performance_scheduling/performance_scheduling.csv")