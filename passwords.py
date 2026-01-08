import json
import settings
import time
#create empty variables to check username and password
username_checker = ""
password_checker = ""

#create empty dictionary to store usernames and passwords in json format
passwords_store = {
    "test" : "test123"

}


#load passwords from json file
with open("passwords.json") as file:
  passwords_store = json.load(file)





def Login():
  login = False
  while not login:
      settings.TextDelay("Please enter your username: ")
      print("")
      username_checker = input()
      time.sleep(1)

      if username_checker in passwords_store:
        settings.TextDelay("Please enter your password: ")
        print("")
        password_checker = input()
        if password_checker == passwords_store[username_checker]:
            settings.TextDelay("Password entered successfully you may now proceed")
            print("")
            login = True
            time.sleep(1)
 

        while password_checker not in passwords_store.values():
            settings.TextDelay("Password Incorrect Please Try Again: ")
            print("")
            password_checker = input("Please enter your password: ")
      else:
          settings.TextDelay("User not recognised please try again")


def NewPassword():
  new_user = False
  while not new_user:
    settings.TextDelay("Please enter a new username: ")
    print("")
    new_username = input()
    if new_username not in passwords_store:
      settings.TextDelay("Please enter a new password: ")
      print("")
      new_password = ""
      while len(new_password) < 8:
        new_password = input()
        if len(new_password) < 8:
          settings.TextDelay("Password must be at least 8 characters long")
          print("")
          continue
        else:
          passwords_store.update({new_username : new_password})
          with open("passwords.json", "w") as file:
            json.dump(passwords_store, file)
          settings.TextDelay("Password successfully created you may now proceed")
          print("")
          new_user = True

    else:
      settings.TextDelay("Username already in use please try again")
      print("")
      continue