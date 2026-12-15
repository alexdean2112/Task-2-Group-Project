import csv 
def menu():
 while True:
  print("Welcome to ticket Management")
  print("Enter 0 for main menu")
  print("Enter 1 for Add ticket")
  print("Enter 2 for View ticket")
  print("Enter 3 for update ticket")
  print("Enter 4 for delete ticket")
  menu_choice = input("")
#displays the menu options

  if menu_choice == "1":
    while True:
     name = input("Ticket name (or 0 to go back): ")
     if name == "0":
       break # returns back to the main menu
     price = input("Price: ")
     quantity = input("Quantity: ")
     add_ticket(name, price, quantity) #enter values then calls the add function

  elif menu_choice == "2":
    while True:
     view_ticket() #calls the view function
     if input("0 to go back:") == "0":
       break# returns back to the main menu
   
  elif menu_choice == "3":
   while True:
     name = input("Ticket name (or 0 to go back): ")
     if name == "0":
       break # returns back to the main menu
     price = input("Updated Price: ")
     quantity = input("Updated Quantity: ")
     update_ticket(name, price, quantity) # enters values then calls the update function
     
     
  elif menu_choice =="4":
   while True:
     name = input("Name of ticket to delete(or 0 to go back)")
     if name == "0":
       break # returns back to the main menu
     delete_ticket(name) #enters the name then calls the delete function
  elif menu_choice == "0":
    print("0 entered")
    return
  else:
   print("incorrect input, Must enter a digit between 0-4")

def add_ticket(name,price,quantity):
  try:
   price_value = float(price)
   quantity_value = int(quantity)
   if price_value < 0 or quantity_value < 0 : # compares values to 0
     return("Price and quantity cannot be a negative value")
  except ValueError:
    return("Enter a valid price or quantity")
  
  with open("ticket_list.csv", "a") as file:
   file.write(f"{name},{price},{quantity}\n")
  print("Ticket added")       # writes the new ticket data into the csv file
  return
     
     
     
def view_ticket():
 with open ("ticket_list.csv") as file:
    reader = csv.reader(file)
    next(reader)
    for row in reader:
     print("Name:",row[0], "  Price: £" + row[1], "  Quantity:",row[2])     
# displays the tickets from the csv file skipping the first row(header)

def update_ticket(name,price,quantity):
  with open("ticket_list.csv", "r") as file:
   lines = file.readlines()
     
   try:
     price_value = float(price)
     quantity_value= int(quantity)
     if price_value < 0 or quantity_value < 0 : # compares the values to 0
       return("Price and quantity cannot be a negative value")
   except ValueError:
      return ("Enter a valid price or quantity")
   found = False
   with open("ticket_list.csv", "w") as file:
            for line in lines:
                if line.startswith(name + ","):
                 file.write(f"{name},{price},{quantity}\n")
                 found =True  #found is True when an existing ticket matches the name entered
                else:
                 file.write(line)
   if found:
    print("Ticket updated")
   else:
    print("Invalid ticket name")
      # prints the result
def delete_ticket(name):
  with open ("ticket_list.csv","r") as file :
    lines= file.readlines()
  with open("ticket_list.csv", "w") as file:
    deleted = False

    for line in lines:
     if line.split(",")[0].strip() == name and not deleted:
      deleted = True
     else:
      file.write(line)
# delets the row of tickdt data if a matching name is found
  if deleted:
    print("Ticket deleted.")
  else:
    print("Ticket not found.")
  # prints the results

if __name__ == "__main__":
    menu()

