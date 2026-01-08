#create a function to add in spending, category, date, amount, where
#greggs £5 food 08/01/2026
#transactions = {1002: {"category": "food", "amount": 5, "date": "08/01/2026", "where": "greggs"}}}
#with open("transactions.json", "w") as file: json.dumps(transactions, file)

from menus import MainMenu
import settings
transactions = {"1002": {"category": "food", "amount": 5, "date": "08/01/2026", "where": "greggs"}}

def AddTransaction():
  n = 1003
  settings.TextDelay("Please enter the category of the transaction: ")
  category =  input()
  settings. TextDelay("Please enter the amount of the transaction: ")
  amount = input()
  settings.TextDelay("Please enter the date of the transaction: ")
  date = input()
  settings.TextDelay("Please enter the location of the transaction: ")
  location = input()

  transactions.update({f"{n}": {"category": category, "amount": amount, "date": date, "where": location}})
  n += 1
  print(transactions)

