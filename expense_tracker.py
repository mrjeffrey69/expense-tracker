
# name :(description,price) a dictionary with the name key and tuple of desc and price for value , to track expenses
expenses = {}

def add_expense(name,desc,price):
    expenses.update({name:(desc,price)})
    print(f'expense {name} was added') 
def show_expenses():
    # check if expenses is empty or not
    if expenses == {}:
        print('no expenses found to display')
    for expense in expenses:
        print(f"expense: {expense}")
        print(f'description: {expenses[expense][0]}')
        print(f"price: ${expenses[expense][1]}")


def update_expense(name):
    if name not in expenses.keys():
        print(f"expense {name} was not found within your expenses")
        return 
    choice = input('what would you like to update(name,desc,price): ')
    match choice:
        case 'name':
            new_name = input('enter new name: ')
            expenses.update({new_name:(expenses[name][0],expenses[name][1])})
            delete_expense(name)
            print(f'expense {name} changed to {new_name}')
        case 'desc':
            new_desc = input('enter new desc: ')
            expenses.update({name:(new_desc,expenses[name][1])})
            print('description updated')
        case 'price':
            new_price = input('enter new price: ')
            #check if price is number
            if not new_price.isdigit():
                print(f"{new_price} is not a valid number")
                return
            
            new_price = int(new_price)
            expenses.update({name:(expenses[name][0],new_price)})

            


def delete_expense(name):
    if name not in expenses:
        print(f"expense {name} was not found within your expenses")
    expenses.pop(name)
    print(f'expense {name} was deleted')

def summary():
    total = 0
    for expense in expenses:
        total += expenses[expense][1]
        print(f'{expense}:{expenses[expense][1]}') 
    print(f"total = ${total}")
        
def main():
    is_running = True

    while is_running:
        print("Expense Tracker")
        print('1.add expense')
        print('2.show expenses')
        print('3.update expense')
        print('4.delete expense')
        print('5.summary of expenses')
        print('6.Quit')

        choice = input('enter your option(1,2,3,4,5,6): ')
     
        match choice:

            case '1':
                name = input('enter the name of expense: ').lower()
                desc = input('enter the description of expense: ')
                price = input('enter the price of expense: ')
                #check if price is number
                if not price.isdigit():
                    print(f"{price} is not a valid number")
                    continue
                price = int(price)
                add_expense(name,desc,price)
            case '2':
                show_expenses()
            case '3':
                name = input('enter the name of expense: ').lower()
                update_expense(name)
            case '4':
                name = input('enter the name of expense: ')
                delete_expense(name)
            case '5':
                summary()
            case '6':
                print('goodbye')
                is_running = False
            # if the user's choice was not between 1-5 , give the user an error
            case _:
                print(f"{choice} is not a valid option , please enter a number between 1-5")
                continue



if __name__ == "__main__":
    main()