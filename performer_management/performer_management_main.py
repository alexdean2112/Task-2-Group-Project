import performer_management_functionality as pmf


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
                pmf.add_performer()

        except:
            pass
