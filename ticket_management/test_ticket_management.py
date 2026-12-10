import csv
from ticket_management_main import(
  add_ticket,
  view_ticket,
  update_ticket,
  delete_ticket,
)


def get_tickets():
 with open("ticket_list.csv") as file:
     return list(csv.DictReader(file))


def test_csv_header():
 tickets = get_tickets()
 assert tickets[0].keys() == {"name", "price", "quantity"}
    
def test_prices():
 for ticket in get_tickets():
  float(ticket["price"])   
  
def test_quantities():
 for ticket in get_tickets():
     assert 0 < int(ticket["quantity"]) 

def test_names():
   for ticket in get_tickets():
     assert (ticket["name"]) != ""    

def test_add_ticket():
  assert add_ticket("Test","-1","10") == "Price and quantity cannot be a negative value"
  assert add_ticket("Test","1","-10")=="Price and quantity cannot be a negative value"
  assert add_ticket("Test","-1","-10")=="Price and quantity cannot be a negative value"
  assert add_ticket("Test","test","10")=="Enter a valid price or quantity"
  assert add_ticket("Test","1","test")=="Enter a valid price or quantity"
  assert add_ticket("Test","test","test")=="Enter a valid price or quantity"
  

  
def test_update_ticket():
  assert update_ticket("VIP","-1","10") == "Price and quantity cannot be a negative value"
  assert update_ticket("VIP","1","-10") == "Price and quantity cannot be a negative value"
  assert update_ticket("VIP","-1","-10") == "Price and quantity cannot be a negative value"
  assert update_ticket("VIP","test","10")=="Enter a valid price or quantity"
  assert update_ticket("VIP","1","test")=="Enter a valid price or quantity"
  assert update_ticket("VIP","test","test")=="Enter a valid price or quantity"
 
def test_delete_ticket():
  name = "temp_ticket"
  add_ticket(name,"10","10")
  delete_ticket(name)
  assert all(ticket["name"] != name for ticket in get_tickets())