#orders.py
from account import Account, find_account  #Used to to verify exsisting user accounts from account.py
'''Represents a buy order for exsisting user'''
class Bidding:
    def __init__(self,stock_name: str, bidding_price: float, amount: int, user_id: int):
        self.stock_name = stock_name
        self.bidding_price = bidding_price
        self.amount = amount
        self.user_id = user_id
    
 
class Asking:
    def __init__(self,stock_name: str, asking_price: float, amount: int, user_id: int):
        self.stock_name = stock_name    
        self.asking_price = asking_price
        self.amount = amount
        self.user_id = user_id
'''Collects and Validates buy order, appends bid object.'''        
def create_bidding(accounts, biddings):  #validates user id is valid 
        while True:
            user_input = input("Enter User ID (or type cancel to quit): ").strip()
            if user_input.lower() == "cancel":
                return None
            try:
                user_id = int(user_input)
            except ValueError:
                print("please enter a valid whole number.")
                continue
            if find_account(accounts, user_id) is None:
                print("Account was not found. Please enter your account again.")
                continue
            else:
                break
        
        while True:  #collects stock ticker
            stock_name = input("Enter the ticker name of stock you are purchasing (or tpye cancel to quit):  ").strip()
            if stock_name.lower() == "cancel":
                return None
            if stock_name == "":
                print("Stock name cannot be empty. Please try again")
                continue
            else:
              stock_name = stock_name.upper()
              break
       
        while True: #validates bidding price is greater than 0
            price_input = input("Please enter your bidding price (or type cancel to quit): ").strip()
            if price_input.lower() == "cancel":
                return None
            try:
                bidding_price = float(price_input)
                
            except ValueError:
                print("Please enter a valid number.")
                continue
            if bidding_price <= 0:
                print("Price must be greater than 0. Please try again")
                continue
            else:
                 break
       
        while True: #validates that amount bidding on is whole number of sshares
            amount_input = input("Enter the number of shares you would like to bid on (or type cancel to quit): ").strip()
            if amount_input.lower() == "cancel":
                return None
            try:
                amount = int(amount_input)
            except ValueError:
                print("Please enter a whole number.")
                continue
            if amount <= 0:
                print("please enter a number greater than 0.")
                continue 
            else:
                break
         #creates bdding object and saves it to shared list.   
        new_bidding = Bidding(stock_name, bidding_price, amount, user_id)
        biddings.append(new_bidding)
        return new_bidding
'''Collects and validates sell trade, appends asking, or returns to main menu'''       
def create_asking(accounts, askings):
            while True:  #validates user id is valid 
                user_input = input("Enter User ID (or type cancel to quit): ").strip()
                if user_input.lower() == "cancel":
                    return None
                try:
                    user_id = int(user_input)
                except ValueError:
                    print("please enter a valid whole number.")
                    continue
                if find_account(accounts, user_id) is None:
                    print("Account was not found. Please enter your account again.")
                    continue
                else:
                    break
            
            while True: #collects stock ticker
                stock_name = input("Enter the ticker name of stock you are selling (or tpye cancel to quit):  ").strip()
                if stock_name.lower() == "cancel":
                    return None
                if stock_name == "":
                    print("Stock name cannot be empty. Please try again")
                    continue
                else:
                    stock_name = stock_name.upper()
                    break
            while True: #validates user input for selling price is greater than 0
                price_input = input("Please enter your asking price (or type cancel to quit): ").strip()
                if price_input.lower() == "cancel":
                    return None
                try:
                    asking_price = float(price_input)
                    
                except ValueError:
                    print("Please enter a valid number.")
                    continue
                if asking_price <= 0:
                    print("Price must be greater than 0. Please try again")
                    continue
                else:
                    break
            while True: #Validate that amount is a positive whole number of shares
                amount_input = input("Enter the number of shares you would like to sell (or type cancel to quit): ").strip()
                if amount_input.lower() == "cancel":
                    return None
                try:
                    amount = int(amount_input)
                except ValueError:
                    print("Please enter a whole number.")
                    continue
                if amount <= 0:
                    print("please enter a number greater than 0.")
                    continue 
                else:
                    break
                
            new_asking = Asking(stock_name, asking_price, amount, user_id)
            askings.append(new_asking)
            return new_asking



