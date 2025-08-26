import datetime
from datetime import datetime

print("Welcome to Your daily Diary app. :)")

def menu():
  
  print("press 1 to write entry")
  print('press 2 to add entry')
  print("press 3 to view your entries")
  print("press 4 to search entries")
  print("press 5 to exit")




def write_entry():
    Entry = input('whats up on your mind today:  ')

    with open('diary.txt', 'w') as file:
        file.write(str(datetime.now()) + '\n')

        file.write(Entry)

        print("entry saved successfully")

def add_entry():
    Entry = input("whats up today: ")
    with open('diary.txt', 'a') as file:
     file.write(str(datetime.now()) + '\n')

     file.write(Entry)
     print('added successfully')


def view_entries():
    with open("diary.txt", 'r') as file:
        content = file.read()
        if content == '':
            print("no entries found")
        else:
            print(content)    


def search_entries():
    keyword = input("enter a keyword to search: ")
    found = False
    with open("diary.txt", 'r') as file:
        for search in file:
            if keyword in search:
                print(search.strip())
                found = True
        if not found:
                print("no entries matched")

choice = 0
while choice != 5:
    menu()
    choice = int(input("enter your choice: "))                
                

    if choice == 1:
      write_entry()
    elif choice == 2:
      add_entry()

    elif choice == 3:
      view_entries()
    
    elif choice == 4:
      search_entries()    

    elif choice == 5:
      print('goodbye')

    else:
        print('invalid choice') 