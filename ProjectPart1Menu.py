
#Main menu interface 

'''
Going to need 4 options bid sell create account and exit 
'''





# Account class first functions 

class Account: 
    
    next_id = 1001
    
    
    def __init__(self, first_name, last_name, email):
        
        self.first_name = first_name
        
        self.last_name = last_name
        
        self.email = email 
        
        
        self.user_id = Account.next_id
        
        Account.next_id += 1
        
        
        
        




    
#account find
def find_account(accounts, user_id):
    
    for account in accounts:
        
        if account.user_id == user_id:
            
            return account
        
    return None



     
def create_account(accounts):
    
    first_name = input('Enter your first name: ')
    last_name = input('Enter your last name: ')
    email = input('Enter your email address: ')
    
    
    account = Account(first_name, last_name, email)
    
    accounts.append(account)
    
    print('\nAccount created!\n')
    
    print('Hello', account.first_name)
    print('Your user ID is: ', account.user_id)
    
    


#main menu will go last, we will add the functions into the prints

def main_menu():
    accounts = []
    biddings = []
    askings = []
    
    
    while True :
        
        print('\nWelcome to the Dallas Cav stock exchange main menu.')
        
        print('\nType the number in front of your desired function, e.g., "1"\n')
        
        print('1. Create an account\n')
        
        print('2. Make a stock bidding\n')
        
        print('3. Make a stock asking\n')
        
        print('4. Exit the stock exchange main menu\n')
        
        
        option = input('\nPlease choose an option: \n')
        
        
        if option == '1':
           print('\nCreating an account\n')
           create_account(accounts)
           
        elif option == '2':
            new_bidding = create_bidding(accounts, biddings)
            if new_bidding is not None:
                match_orders(biddings, askings, write_trade_record)
                    print('\nMaking a stock bidding\n')
            
            
        elif option == '3':
           
            new_asking = create_asking(accounts, askings)
            if new_asking is not None: 
                match_orders(biddings, askings, write_trade_record)
                     print('\nMaking a stock asking\n')
                
        elif option == '4':
            print('\nExiting main menu, thanks for using the exchange\n')
            
            break
            
        else: 
            print('\nInvalid option, try again\n')
            
            
            

main_menu()
        
     
