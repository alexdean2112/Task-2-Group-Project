import pytest
from stage_management_main import (
    add_stage,
    delete_stage,
    stage_main,
    stage_menu,
    update_stage,
    view_stage,
)

def test_add_stage():
    stages = []
    assert add_stage("pyramid", 10000, "west field")  == True
    assert add_stage("pyramid",-1 , "west field")  == "\nPlease enter a valid capacity."
    assert add_stage("pyramid", "10000", "west field")  == "\nPlease enter a valid capacity."
    
    
    
    
    