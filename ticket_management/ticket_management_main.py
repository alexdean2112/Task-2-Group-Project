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
    add_ticket()
    
  elif menu_choice == "2":
   view_ticket()
  elif menu_choice == "3":
   update_ticket()
  elif menu_choice =="4":
   delete_ticket()
  elif menu_choice == "0":
    print("0 entered")
  else:
   print("incorrect input, Must enter a digit between 0-4")
#runs functions depending on which input is selected 
def add_ticket():
    while True:
     
     
      name = input("Ticket name (or 0 to go back): ")
      if name == "0":
        return # returns back to the main menu
      try:
       price = float(input("Price: ")) 
       quantity = int(input("Quantity: "))
       if price < 0 or quantity < 0 :
         print("Price and quantity cannot be a negative value")
         continue #checks no negaitve values are entered
      except ValueError:
        print("Enter a valid price and quantity")
        continue
      with open("ticket_list.csv", "a") as file:
       file.write(f"{name},{price},{quantity}\n")
# opens the csv file and writes the inputted values 
      print("Ticket added.")
     
     
     
def view_ticket():
    while True:
     print("view ticket selected")
     with open ("ticket_list.csv") as file:
           reader = csv.reader(file)
           next(reader)
           for row in reader:
            print(row)
     choice = input("enter 0 to go back")
     if choice == "0":
        print("back to menu")
        return
# displays the tickets from the csv file skipping the first row

def update_ticket():
    while True:
     name = input("Name of ticket you want to update(or 0 to go back)")
     if name == "0":
      return #returns back to the main menu 
     with open("ticket_list.csv", "r") as file:
        lines = file.readlines()
     
     try:
          price = float(input("New price: "))
          quantity = int(input("New quantity: "))
          if price < 0 or quantity < 0 :
           print("Price and quantity cannot be a negative value")
           continue #checks no negative values entered
     except ValueError:
      print("Enter a valid price and quantity")
      continue
     with open("ticket_list.csv", "w") as file:
            for line in lines:
                if line.startswith(name + ","):
                 file.write(f"{name},{price},{quantity}\n")
                 print("Ticket updated")
                else:
                 file.write(line)
                 print("Invalid ticket name ")
      # finds the ticket with the inputted name and writes the updated values
def delete_ticket():
  while True:
    name = input("Name of the ticket you want to delete (or 0 to go back): ")
    if name == "0":
     return
    with open ("ticket_list.csv","r") as file :
      lines= file.readlines()
    with open("ticket_list.csv", "w") as file:
        deleted = False

        for line in lines:
            if line.split(",")[0].strip() == name and not deleted:
                deleted = True
            else:
                file.write(line)

    if deleted:
        print("Ticket deleted.")
    else:
        print("Ticket not found.")
      
menu()


