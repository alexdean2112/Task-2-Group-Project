import pytest
import stage_management_main
from stage_management_main import (
    add_stage,
    delete_stage,
    stage_main,
    stage_menu,
    update_stage,
    view_stage,
)

def test_add_stage():
    stage_management_main.stages.clear()
    assert add_stage("pyramid", 10000, "west field")  == True
    assert add_stage("pyramid", 0, "west field")  == "\nPlease enter a valid capacity."
    assert add_stage("pyramid",-1 , "west field")  == "\nPlease enter a valid capacity."
    assert add_stage("pyramid", "10000", "west field")  == "\nPlease enter a valid capacity."
    
def test_delete_stage():
    stage_management_main.stages.clear()
    add_stage("main stage", 15000, "north field")
    assert delete_stage("main stage") == "Stage deleted."
    assert stage_management_main.stages == []
    assert delete_stage("Llanfairpwllgwyngyllgogerychwyrndrobwllllantysiliogogogoch") == "\nStage not found."
    
    
def test_view_stage(name):
    stage_management_main.stages.clear()
    add_stage("main stage", 15000, "north field")
    assert view_stage("main stage") == ["main stage", 15000, "north field"]
    assert view_stage("Llanfairpwllgwyngyllgogerychwyrndrobwllllantysiliogogogoch") == "\nStage not found."
    assert view_stage(67) == "\nStage not found."


def test_update_stage(name):
    pass

def test_stage_main():
    pass

def test_stage_menu(choice):
    pass
    
    
    