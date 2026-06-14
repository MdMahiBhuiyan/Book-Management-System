from menu import menu
from message import closing_message
from heading import heading

books = []

# def menu():
#     print("1. Create new book")
#     print("2. List of books")
#     print("3. Sell a book")
#     print("4. Update book quantity")
#     print("0. Exit")

# def closing_message():
#     print("closing the shop")
# def heading(heading):
#     print(f"{'#'*60}")
#     print(f"{'-'*21} {heading} {'-'*21}")
#     print(f"{'*'*60}")

while True:

    menu()

    user_input = int(input("Enter your choice: "))
    if(user_input == 0):
      closing_message()
      break

    if(user_input == 1):
        heading("Create new book")
        

        book_name = input("Enter Book Name: ")
        book_quantity = int(input("Enter Initial Book Quantity: "))

        new_book = {
            "name": book_name,
            "quantity": book_quantity
        }

        books.append(new_book)

        print(f"Book Name:{book_name} Successfully Added")
        
        print("1. Back")
        print("0. Exit")
        
        

        user_input_add = int(input("Enter your choice: "))

        if(user_input_add == 0):
            closing_message()
            break


    if(user_input == 2):
          heading("List of book")

          print(f"{"Book Name":<30}{"Quantity":>10}")
          print(f"{'-'*50}")

          for book in books:
            print(f"{book['name']:<30}{book['quantity']:>10}")
            print(f"{'-'*50}")

            print("1. Back")
            print("0. Exit")
            user_input_add = int(input("Enter your choice: "))
            if(user_input_add == 0):
              closing_message()
              break

    if(user_input == 3):
        heading("Sell a book") 

        search_book_name = input("Enter book name:")
        print(f"Search Book Name:")

        for book in books:
            inventory_book_name = book["name"]
            if (search_book_name == inventory_book_name):
                found = True
                print("The requested book Found!")

                sell_quantity = int(input("Enter Sell Quantity:"))
                inventory_quantity = book["quantity"]

                if(sell_quantity <= inventory_quantity):
                    book["quantity"] = inventory_quantity - sell_quantity
                
                    break

                    # user_input_sell = int(input("Enter your Choice: "))
                    # if(user_input_sell == 0):
                    #  print("closing the dokan")
                    #  break   
        if(found == False):
                   print("The request book was not found")

        print("1. Back")
        print("0. Exit")
        user_input_sell = int(input("Enter your choice: "))
        if(user_input_sell == 0):
            closing_message()
            break
                 
    if(user_input == 4):
        found = False
        heading("Update a Book")
        
            
        search_book_name = input("Enter Book Name: ")

        for book in books:
            inventory_book_name = book["name"]
            if(search_book_name == inventory_book_name):
                found = True
                print("The requested book Found!")
                
                update_quantity = int(input("Enter Update Quantity: "))
                inventory_quantity = book["quantity"]

                if(update_quantity > 0):
                    book["quantity"] = inventory_quantity + update_quantity
                
                break
        if(found == False):
               print("The requested book was not found")

        
               print("1. Back")
               print("0. Exit")
            
               user_input_add = int(input("Enter your choice: "))
        if(user_input_add == 0): 
               closing_message()
               break
           
    if(user_input == 5):
        found = False
        heading("Delete a Book")

        search_book_name = input("Enter Book Name: ")

        for book in books:
            if search_book_name == book["name"]:
                found = True
            books.remove(book)   
            print("Book successfully deleted!")
            break

        if not found:
            print("The requested book was not found")

        print("1. Back")
        print("0. Exit")
        user_input_add = int(input("Enter your choice: "))

        if user_input_add == 0:
            closing_message()
            break