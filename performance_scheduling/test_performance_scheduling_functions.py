import pytest
import performance_scheduling.performance_scheduling_functions as psf
from performance_scheduling_functions import (
    assign_performer
)

def test_assign_performer():
    
    assert assign_performer("please work", "test",1900,2000) == "Perfromer not found"
    assert assign_performer("test","a",1800,1900) == "Stage not found"
    assert assign_performer("please work", "a", 1900,2000) == "Performer assigned"
    
    assert assign_performer("please work", "a", 2500,2000) == "Invalid time"
    assert assign_performer("please work", "a", 2000,2500) == "Invalid time"
    assert assign_performer("please work", "a", -2000,2100) == "Invalid time"
    assert assign_performer("please work", "a", 1900,-2000) == "Invalid time"
        