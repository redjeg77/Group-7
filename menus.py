import settings
import time
import passwords
def LoginMenu():
  main_menu = False
  title = "Welcome to the Personal Expenses Tracker App"
  while not main_menu:
    print("*" * (len(title) + 4))
    print("* " , end="")
    settings.TextDelay(title)
    print(" *")
    print("*" * (len(title) + 4))
    time.sleep(1.5)
    settings.TextDelay("Please select an option")
    print("")
    settings.TextDelay("1. Login")
    print("")
    settings.TextDelay("2. New User")
    print("")
    settings.TextDelay("3. Exit")
    print("")
    choice = input()
    if choice == "1":

      passwords.Login()
      main_menu = True
    if choice == "2":

      passwords.NewPassword()
    if choice == "3":
      settings.TextDelay("Thank you for using the Personal Expenses Tracker App")
      main_menu = True
      time.sleep(1)
      exit()

def MainMenu():
    title = "Welcome to your personal expense tracker."
    print("*" * (len(title) + 4))
    print("* " , end="")
    settings.TextDelay(title)
    print(" *")
    print("*" * (len(title) + 4))
    print("")
    time.sleep(1.5)
    settings.TextDelay("Please select an option")
    print("")
    settings.TextDelay("1. View Expenses")
    print("")
    settings.TextDelay("2. Add Expense")
    print("")
    settings.TextDelay("3. Edit Expense")
    print("")
    settings.TextDelay("4. Delete Expense")
    print("")
    settings.TextDelay("5. Exit")
    print("")
    choice = input()
    if choice == "1":
        print("View Expenses")
       # ViewExpenses()
    if choice == "2":
        print("Add Expense")
        #AddExpense()
    if choice == "3":
        print("Edit Expense")
        #EditExpense()
    if choice == "4":
       print("Delete Expense")
       #DeleteExpense()  
    if choice == "5":
      print("Thank you for using the Personal Expenses Tracker App")
      exit()