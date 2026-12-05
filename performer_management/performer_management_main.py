import performer_management_functionality as pmf
import csv as csv


def performer_management_main():
    while True:
        try:
            choice = int(input("Please choose an option:\n"
                               "1: Add\n"
                               "2: Update\n"
                               "3: Delete\n"
                               "4: View\n"
                               "5: View All\n\n"))

            if choice == 1:

                name = input("\n\nWhat is the name of your performer? ")
                genre = input("\n\nWhat is the genre of your performer? ")
                email = input("\n\nWhat is the email of your performer? ")
                pmf.add_performer(name, genre, email,
                                  "performer_management/performers.csv")

                break

            if choice == 2:

                choice = int(input("What value are you updating?:\n"
                                   "1: Name\n"
                                   "2: Genre\n"
                                   "3: Email\n\n"))

                if choice == 1:

                    name = input("What is the value you want to change? ")
                    change_name = input(
                        "What is the value you are changing it to? ")
                    pmf.update_performer(
                        name, change_name, 0, "performer_management/performers.csv")

                    break

                if choice == 2:
                    genre = input("What is the value you want to change? ")
                    change_genre = input(
                        "What is the value you are changing it to? ")
                    pmf.update_performer(
                        genre, change_genre, 1, "performer_management/performers.csv")

                    break

                if choice == 3:

                    email = input("What is the value you want to change? ")
                    change_email = input(
                        "What is the value you are changing it to? ")
                    pmf.update_performer(
                        email, change_email, 2, "performer_management/performers.csv")

                    break

            if choice == 3:

                choice = int(input("What value are you deleting?:\n"
                                   "1: Name\n"
                                   "2: Genre\n"
                                   "3: Email\n\n"))

                if choice == 1:

                    name = input("What is the value you want to delete? ")
                    pmf.delete_performer(
                        name, 0, "performer_management/performers.csv")

                    break

                if choice == 2:

                    genre = input("What is the value you want to delete? ")
                    pmf.delete_performer(
                        genre, 1, "performer_management/performers.csv")

                    break

                if choice == 3:

                    email = input("What is the value you want to delete? ")
                    pmf.delete_performer(
                        email, 2, "performer_management/performers.csv")

                    break

            if choice == 4:

                choice = int(input("What value are you searching for?:\n"
                                   "1: Name\n"
                                   "2: Genre\n"
                                   "3: Email\n\n"))

                data = pmf.read_csv("performer_management/performers.csv")

                if choice == 1:

                    name = input("What name are you searching for? ")

                    for item in data:
                        if item[0] == name:
                            print(item)
                        else:
                            pass

                    break

                if choice == 2:

                    genre = input("What genre are you searching for? ")

                    for item in data:
                        if item[1] == genre:
                            print(item)
                        else:
                            pass

                    break

                if choice == 3:

                    email = input("What email are you searching for? ")

                    for item in data:
                        if item[2] == email:
                            print(item)
                        else:
                            pass

                    break

            if choice == 5:

                data = pmf.read_csv("performer_management/performers.csv")

                for item in data:
                    print(f"{item[0]} - {item[1]} - {item[2]}")

                break

            else:
                print(
                    "\033[31m", "\nPlease select a valid option 1,2,3,4 or 5\n", "\033[0m")
        except:
            pass
    while True:
        try:
            choice = int(input("\nWould you like to close the CLI?:\n"
                               "1: Yes\n"
                               "2: No\n\n"))

            if choice == 1:
                print("Goodbye")
            elif choice == 2:
                performer_management_main()
            else:
                raise ValueError

        except ValueError:
            print(
                "\033[31m", "\nPlease select a valid option 1 or 2\n", "\033[0m")


performer_management_main()
