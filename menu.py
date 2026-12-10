from storage import save_holdings, load_holdings # This imports the save_holdings and load_holdings functions from the storage module.
from validators import convert_valid_input_to_float, validate_ticker_input, validate_date_input # This imports the validate_date_input, validate_ticker_input and convert_valid_input_to_float functions from the validators module.
from holding import Holding # This imports the Holding class from the holding module.
import math # This imports the math module/library so I can use isclose function to check whether a quantity subtraction between two floats is close to one

HOLDINGS_FILEPATH = "data/holdings.json" # This is the file path to the holdings.json file. It is used to load and save the holdings data.

def ask_for_user_input(user_prompt, validation_function, error_message): # This function is used to ask the user for input and validate it using a specified validation fucntion. if the input is not valid, it will print an error message and ask for input again. If the user inputs "quit", the function will return None to indicate that the user wants to quit.
    while True: # This is an infinite loop that will keep asking the user for input until they provide a valid input or choose to quit.
        user_input = input(user_prompt) #  This asks the user for input using the sepcified prompt and stores the input in a variable called user_input.
        if user_input.strip().upper() == "QUIT" or user_input.strip().upper() == "CANCEL": # This chgecksthat the user input is not "quit" or "cancel", which is not a valid input. If the user inpuit is "quit" or "cancel", the function will return None to indicate that the user wants to quit.
            return None # Return None to indicate that the user wants to quit.
        
        validated_input = validation_function(user_input) # This calls the specified validation function with the uiser input and stores the result in a variable called validated_input. If the input is valid, the validation function will return the validated input. If the input is not valid, the validation function will return None.
        
        if validated_input is not None: # This checks if the validated input is not None, which means the input was valid. If the input was valid, the function will return the validated input.
            return validated_input # Return the validated input.

        else: # This checks the validated input is None, which means the input was not valid. If the input was not valid, the function will print an error message and ask for input again.
            print(error_message) # Print the specified error message to inform the user that their input was not valid.

def buy(holdings): # This function is used to buy a stock and add it to the portfolio. It takes in the holdings dictionary as an argument and updates the holdings dictionary. The function will ask the user for input to buy a stock and add it to the portfolio. The function will validate the user input using the specified validation functions. If the user chooses to quit, the function will return the original holdings dictionary.
    ticker = ask_for_user_input("Please enter the ticker symbol of the stock you bought. Reply with quit or cancel to cancel adding the stock purchase to your portfolio: ", validate_ticker_input, "Invalid ticker symbol, please try again.") # This calls the ask_for_valid_input function and passes in the prompt for the user to enter the ticker symbol of the stock they bought. The user input is then validated for a valid ticker symbol using the validate_ticker_input function. If the input is not valid, then nothing is returned. The validated input is then stored in a variable called ticker.
    if ticker is None:
        print("Cancelling adding the stock purchase to your portfolio")
        return 

    date_bought = ask_for_user_input("Please enter the date you bought the stock (YYYY-MM-DD). Reply with quit or cancel to cancel adding the stock purchase to your portfolio: ", validate_date_input, "Invalid date format, please try again.") # This calls the ask_for_valid_input function and passes in the prompt for the user to enter the date they bought the stock. The user input is then validated for a valid date using the validate_date_input function. If the input is not valid, nothing is returned. The validated input is then stored in a variable called date_bought.
    if date_bought is None: # This checks if the date_bought variable is None, which means the user chose to quit the program. If the user chose to quit, the function will return the original holdings dictionary.
        print("Cancelling adding the stock purchase to your portfolio")
        return 
    
    purchase_price = ask_for_user_input("Please enter the purchase price of the stock. Reply with quit or cancel to cancel adding the stock purchase to your portfolio: ", convert_valid_input_to_float, "Invalid purchase price, please try again.") # This calls the ask_for_valid_input function and passes in the prompt for the user to enter the purchase price of the stock. The user input is then validated for a valid float using the convert_valid_input_to_float function. If the input is not valid, then nothing is returned. The validated input is then stored in a variable called purchase_price.
    if purchase_price is None: # This checks if the purchase_price variable is None, which means the user chose to quit the program. If the user chose to quit, the function will return the original holdings dictionary.
        print("Cancelling adding the stock purchase to your portfolio") 
        return 

    quantity = ask_for_user_input("Please enter the quantity of the stock you bought. Reply with quit or cancel to cancel adding the stock purchase to your portfolio: ", convert_valid_input_to_float, "Invalid quantity, please try again.") # This calls the ask_for_valid_input function and passes in the prompt for the user to enter the quantity of the stock they bought. The user input is then validated for a valid float using the convert_valid_input_to_float function. If the input is not valid, then nothing is retuned. The validated input is then stored in a variable called quantity.
    if quantity is None: # This checks if the quantity variable is None, which means the user chose to quit the program. If the user chose to quit, the function will return the original holdings dictionary.
        print("Cancelling adding the stock purchase to your portfolio")
        return 

    print(f"Ticker: {ticker} \nDate Bought: {date_bought} \nPurchase Price: {purchase_price} \nQuantity: {quantity}") # This prints the ticker, date bought, purchase price, and quantity of the stock that the user entered. This is done to confirm that the user entered the correct information.

    if ticker in holdings: # This checks if the ticker symbol is already in the dictionary of holdings. If the ticker symbol is already in the dictionary of holdings, then the function will print a message to inform the user that they already own this stock and will update the existing holding with the new quantity and purchase price. If the date bought of the second holding of the ticker is at a later date than the stored date then the date_bought variable is updated to the most recent date shares of that ticker were purchased, otherwise it remains the same stored date bought value. Both the quantity and purchase price are updated. If the ticker symbol is not in the dictionary of holdings, then the function will create a new holding and add it to the dictionary of holdings.
        if date_bought > holdings[ticker].date_bought:
            holdings[ticker].date_bought = date_bought # This updates the date bought of the existing holding with the new date bought that the user entered. This is done to ensure that the date bought of the existing holding reflects the most recent purchase date.
            print(f"You already own {ticker} and the date you entered is later than the date of your most recent recorded purchase. Updating the existing holding with the more recent date, new purchase price, and new quantity.") # This prints a message to inform the user that they already own this stock and the date they entered is later than the date they bought it. The function will update the existing holding with the new date, quantity, and purchase price.

        else: # This checks if the date bought of the second holding of the ticker is at an earlier date than or equal to the stored date then the date_bought variable is not updated and remains the same stored date bought value. The quantity and purchase price are still updated.
            print(f"You already own {ticker} and the date you entered is earlier than or equal to the date of your most recent recorded purchase. Updating the existing holding with the new purchase price and new quantity.") # This prints a message to inform the user that they already own this stock and the date they entered is later than the date they bought it. The function will update the existing holding with the new information.            
        
        holdings[ticker].purchase_price = ((holdings[ticker].purchase_price * holdings[ticker].quantity) + (purchase_price * quantity)) / (holdings[ticker].quantity + quantity) # This updates the purchase price of the existing holding by calculating the weighted average of the purchase price and quantity of the existing holding and the new purchase price and quantity. This is done to ensure that the purchase price of the existing holding reflects the average cost of all shares owned.
        holdings[ticker].quantity += quantity # This updates the quantity of the existing holding by adding the quantity of the new purchase to the quantity of the existing holding. This is done to ensure that the quantity of the existing holding reflectsthe total number of shares owned.
            
    else: # This checks if the ticker symbol is not in the dictionary of holdings. If the ticker symbol is not inthe dictionary of holdings, thenthe function will create a new holding and add it tothe dictionary of holdings.

        holding = Holding(ticker, date_bought, purchase_price, quantity) # This creates a new instance of the Holding class with the ticker, date bought, purchase price, and quantity that the user entered. The current price is not provided, so it will be initialized to the purchase price.

        holdings[ticker] = holding # This adds the new holding to the dictionary of holdings with the ticker symbol as the key and the holding object as the value.

def sell(holdings): # This function is used to sell a stock and remove it from the portfolio. It takes in the holdings dictionary as an argument and updates the holdings dictionary. The function will ask for the users input of a holding to sell. 
        
    ticker = ask_for_user_input("Please enter the ticker symbol of the stock you want to sell, Reply with quit or cancel to cancel selling the stock from your portfolio: ", validate_ticker_input, "Invalid ticker symbol, please try again.") # This calls the ask_for_valid_input function and passes in the prompt for the user to enter the ticker symbol of the stock they want to sell. The user input is then validated for a valid ticker symbol using the validate_ticker_input function. If the input is not valid, then the user is asked again to enter a valid ticker symbol. The validated input is then stored in a variable called ticker.

    if ticker is None: # This checks if the ticker variable is None, which means the user chose to quit the program. If the user chose to quit, the function will return the original holdings dictionary.
        print("Cancelling selling the stock from your portfolio") # Displays a message to inform the user that the sell transaction has been cancelled.
        return # This returns from the function without making any changes to the holdings dictionary.

    elif ticker not in holdings: # This checks if the ticker symbol is not in the dictionary. If it is not in the dictionary, then the function will print a message to inform the user that they do not own this stock and will prompt the user to enter a valid ticker symbol.
        print(f"You do not own {ticker}. You cannot sell a stock you do not own.") # This prints a message to inform the user that they do not own this stock and cannot sell it.
        return # This returns from the function without making any changes to the holdings dictionary.

    quantity = ask_for_user_input("Please enter the quantity of the stock you want to sell, Reply with quit or cancel to cancel selling the stock from your portfolio: ", convert_valid_input_to_float, "Invalid quantity, please try again. The quantity must be a positive number, and no more than the quantity of your current holding.") # This calls the ask_for_valid_input function and passes in the prompt for the user to enter the quantity of the stock they want to sell. The user input is then validated for a valid float using the convert_valid_input_to_float function. If the input is not valid, then the user is then asked again to enter a valid quantity. The validated input is then stored in a variable called quantity.

    if quantity is None: # This checks if the quantity variable is None, which means the user chose to quit the program. If the user chose to quit, the function will return nothing
        print("Cancelling selling the stock from your portfolio") # Displays a message to inform the user that the sell transaction has been cancelled.
        return # This returns from the function without making any changes to the holdings dictionary.

    elif quantity > holdings[ticker].quantity: # This checks to see if the quantity the user wants to sell is greater than the quantity they currently own. If it is greater, then the function will print a message to inform the user that they cannot sell more than they own and will prompt the user to enter a valid quantity.
        print(f"You cannot sell more shares than you own. You currently own {holdings[ticker].quantity} shares of {ticker}.") # This prints a message to inform the user that they cannot sell more shares than they own and displays the current quantity of shares they own.
        return # This returns from the function without making any changes to the holdings dictionary.

    quantity_remaining = holdings[ticker].quantity - quantity # Calculates the quantity remaining from the holding, after the quantity, the user has inputted, has sold. Storing the answer 

    if math.isclose(quantity_remaining, 0, abs_tol=1e-9): # This checks that the quantity remaining for the stock sold is virtually zero (with a tolerance for closeness to zero being 1e-9). If the quantity remaining for the stock sold is virtually zero, so close to zero (due to floating point precision) then the holding from the dictionary is removed because all the stock was sold
        holdings.pop(ticker) # This removes the ticker holding object keyed by the ticker from the holdings dictionary and returns the holding object remvoed back to the user
        print(f"Selling all stock from the {ticker} holding and removing the {ticker} holding from your portfolio") # This prints an error message saying that all the stock from the holding has been sold and so the holding has been removed

    else:
        holdings[ticker].quantity = quantity_remaining
        print(f"Selling {quantity} shares of stock from the {ticker} holding. This means the {ticker} holding now has {quantity_remaining} shares.")
    
def update_current_price(holdings): # This function is used to update the current price of a stock. It takes in the holdings dictionary as an argument and asks the user for the valid ticker symbol and price to update the price of a holding in the users portfolio
    ticker_to_update_price_on = ask_for_user_input("What is the ticker symbol that you want to update the price on? Reply with quit or cancel to cancel updating the price of the stock.  ", validate_ticker_input, "Invalid ticker symbol, please try again") # This calls the ask_for_valid_input function and passes in the prompt for the user to enter the ticker symbol of the stock they want to update the current price on. The user input is then validated for a valid ticker symbol using the validate_ticker_input function. If the input is not valid, then the user is asked again to enter a valid ticker symbol. The validated input is then stored in a variable called ticker_to_update_price_on.

    if ticker_to_update_price_on is None: # This checks if the ticker to update price onm is None, which means the user chose to quit the program. If the user chose to quit, the function will return Nothing
        print("Cancelling updating the price of the stock") # Displays amessage to inform the user that the updating price fucntion has been cancelled
        return # This returns from the function without updating the price of the holding or making any changes to the holdings dictionary

    elif ticker_to_update_price_on not in holdings: # This checks to see if the user input for the ticker symbol is not already stored in the holdings dictionary, in which case the user input is invalid and the program is unable to update the current price of a ticker symbol that does not exist in the holdings dictionary. As a result, nothing is returned and an error message is displayed
        print(f"You do not own {ticker_to_update_price_on}. You cannot update the price of a stock you do not own.") # This prints a message to inform the user that they do not own this stock and cannot update the price of a stock they do not own.
        return # This returns from the function without updating the price of the holding or making any changes to the holdings dictionary
    
    price_before_updating = holdings[ticker_to_update_price_on].current_price # Storing the current price of a holding before it is updated as the variable . This will help show the user ultimately the sort of price change they have made to the holding so they can visually validate that the update price function has worked

    new_price_for_ticker = ask_for_user_input(f"What is the new price per share of {ticker_to_update_price_on}? Reply with quit or cancel to cancel updating the price of the stock.  ", convert_valid_input_to_float, "Invalid price. Please try again") # This calls the convert_valid_input_to_float function and passes in the prompt for the user to enter the updated price of the stock. The user input is then validated for a valid price using the convert_valid_input_to_float function. If the input is not valid, then the user is asked again to enter a valid ticker symbol. The validated price is then stored in a variable called new_price_for_ticker.

    if new_price_for_ticker is None: # This checks if the price is None, which means the user chose to quit the program. If the user chose to quit, the function will return Nothing
        print("Cancelling updating the price of the stock") # Displays amessage to inform the user that the updating price fucntion has been cancelled
        return # This returns from the function without updating the price of the holding or making any changes to the holdings dictionary

    holdings[ticker_to_update_price_on].current_price = new_price_for_ticker # This changes the current price of the ticker in the holdings dictionary to the user inputted updated current price
    print(f"Updating price operation complete. Price before: {price_before_updating:.2f}. Price after: {new_price_for_ticker:.2f}")

def display_ticker(holdings): # This function is used to display the information of a stock in the portfolio. It takes in the holdings dictionary as an argument and asks the user for the valid ticker symbol to display the information of a holding in the users portfolio
    if not holdings: # This checks if the holdings dictionary is empty, which means the user does not own any stocks in their portfolio. If the holdings dictionary is empty or None, then the function will print a message to inform the user that they do not own any stocks in their portfolio and will return nothing.
        print("You do not own any stocks in your portfolio. Please add a stock to your portfolio before displaying the information of a stock.") # This prints a message to inform the user that they do not own any stocks in their portfolio and cannot display the information of a stock.
        return
    
    ticker_to_display = ask_for_user_input("What is the ticker symbol that you want to display the information of? Reply with quit or cancel to cancel displaying the information of the stock.  ", validate_ticker_input, "Invalid ticker symbol, please try again") # This calls the ask_for_valid_input function and passes in the prompt for the user to enter the ticker symbol of the stock they want to display the information of. The user input is then validated for a valid ticker symbol using the validate_ticker_input function. If the input is not valid, then the user is asked again to enter a valid ticker symbol. The validated input is then stored in a variable called ticker_to_display.
    if ticker_to_display is None: # This checks if the ticker to display is None, which means the user chose to quit the program. If the user chose to quit, the function will return Nothing
        print("Cancelling displaying the information of the stock") # Displays amessage to inform the user that the displaying information fucntion has been cancelled
        return # This returns from the function without displaying the information of the holding or making any changes to the holdings dictionary

    if ticker_to_display not in holdings: # This checks to see if the user input for the ticker symbol is not already stored in the holdings dictionary, in which case the user input is invalid and the program is unable to display the information of a ticker symbol that does not exist in the holdings dictionary. As a result, nothing is returned and an error message is displayed
        print(f"You do not own {ticker_to_display}. You cannot display the information of a stock you do not own.") # This prints a message to inform the user that they do not own this stock and cannot display the information of a stock they do not own.
        return # This returns from the function without displaying the information of the holding or making any changes to the holdings dictionary

    ticker_holding = holdings[ticker_to_display] # This retrieves the holding object from the holdings dictionary using the ticker symbol as the key and stores it in a variable called ticker_holding.
    print(f"Ticker: {ticker_holding.ticker}\n Gain/Loss: {ticker_holding.gain_loss():.2f}\n Market Value: {ticker_holding.market_value():.2f}\n Cost Basis: {ticker_holding.cost_basis():.2f}\n Date Bought: {ticker_holding.date_bought}\n Purchase Price: {ticker_holding.purchase_price:.2f}\n Current Price: {ticker_holding.current_price:.2f}\n Quantity: {ticker_holding.quantity}") # This prints the information of the holding object, including the ticker symbol, profit/loss, market value, cost basis, date bought, purchase price, current price, and quantity.

def display_portfolio_totals(holdings): # This function is used to display the total gain/loss, total market value, total cost basis. It takes in the holdings dictionary as an argument and calcualtes the total gain/loss, total market value, and total cost basis of all the holdings in the portfolio. It then prints the totals to the user.
    if not holdings: # This checks if the holdings dictionary is empty, which means the user does not own any stocks in their portfolio. If the holdings dicitonary is empty,then the fuinction will print a message to inform the user that they do not own any stocks in their poretflio and will return nothing
        print("You do not own any stocks in your portfolio. Please add a stock to your portfolio before displaying the totals of your portfolio.") # This prints a message to inform the user that they do not own any stocks in their portfolio and cannot display the totals of their portfolio.
        return # This returns from the function without displaying the totals of the portfolio or making any changes to the holdings dictionary

    total_gain_loss = 0 # This initializes a variable to store the total gain/loss of all the holdings in the portfolio. It is set to zero initially.
    total_market_value = 0 # This initializes a variable to store the total market value of all the holdings in the portfolio. It is set to zero initially.
    total_cost_basis = 0 # This initializes a variable to store the total cost basis of all the holdings in the portfolio. It is set to zero initially.
    
    for holding in holdings.values(): # This loops through each holding object in the holdings dictionary and calculates the total gain/loss, total market value, and total cost basis of all the holdings in the portfolio. 
        total_market_value += holding.market_value() # This adds the market value of the current holding to the total market value.
        total_cost_basis += holding.cost_basis() # This adds the cost basis of the current holding to the total cost basis.
    
    total_gain_loss = total_market_value - total_cost_basis # This calculates the total gain/loss of all the holdings in the portfolio by subtracting the total cost basis from the total market value.
    print(f"Total Gain/Loss: {total_gain_loss:.2f}\nTotal Market Value: {total_market_value:.2f}\nTotal Cost Basis: {total_cost_basis:.2f}") # This prints the total gain/loss, total market value, and total cost basis of all the holdings in the portfolio.

def main(): # This is the main function that will be executed when the program is run. It will load the holdings from the holdings.json file, display a menu of options to the user, and execute the corresponding function based on the user's input.
    commands = {
        "BUY": buy,
        "BUY STOCK": buy,
        "BUY STOCKS": buy,
        "SELL": sell,
        "SELL STOCK": sell,
        "SELL STOCKS": sell,
        "UPDATE PRICE": update_current_price,
        "UPDATE CURRENT PRICE": update_current_price,
        "CHANGE PRICE": update_current_price,
        "CHANGE CURRENT PRICE OF STOCK": update_current_price,
        "CHANGE CURRENT PRICE OF STOCKS": update_current_price,
        "DISPLAY TICKER": display_ticker,
        "DISPLAY STOCK": display_ticker,
        "SHOW TICKER": display_ticker,
        "SHOW STOCK": display_ticker,
        "SHOW STOCKS": display_ticker,
        "DISPLAY TOTALS": display_portfolio_totals,
        "DISPLAY TOTAL": display_portfolio_totals,
        "SHOW TOTALS": display_portfolio_totals,
        "SHOW TOTAL": display_portfolio_totals,
        "DISPLAY PORTFOLIO TOTALS": display_portfolio_totals,
        "DISPLAY PORTFOLIO TOTAL": display_portfolio_totals,
        "DISPLAY PORTFOLIO STATISTICS": display_portfolio_totals,
        "DISPLAY PORTFOLIO SUMMARY": display_portfolio_totals,
        "SHOW PORTFOLIO TOTALS": display_portfolio_totals,
        "SHOW PORTFOLIO TOTAL": display_portfolio_totals,
        "SHOW PORTFOLIO STATISTICS": display_portfolio_totals,
        "SHOW PORTFOLIO SUMMARY": display_portfolio_totals,
    }  # This is a dictionary that maps the user input commands to the corresponding functions that will be executed. The keys are the user input commands and the values are the functions that will be executed when the user inputs the corresponding command.

    holdings = load_holdings(HOLDINGS_FILEPATH) # This calls the load_holdings function and passes in the file path of the holdings.json file. The function will load the holdings from the file and return a dictionary of holdings. The dictionary is then stored in a variable called holdings. If the file does not exist, then an empty dictionary is returned and stored in the holdings variable.
    
    if not holdings: # This checks if the holdings dictionary is empty, which means the user does not own any stocks in their portfolio. If the holdings dictionary is empty, then the function will print a message to inform the user that they are starting with an empty portfolio and will prompt the user to add a stock to their portfolio.
            print("Starting with an empty portfolio.") # This prints a message to inform the user that they are starting with an empty portfolio.

    valid_commands = "sell, buy, update price, display ticker, display totals" # This is a string that contains the valid commands that the user can enter. This is used to inform the user of the valid commands they can enter.

    while True: # This is an infinite loop that will keep asking the user for input until they provide a valid input or choose to quit.
        user_input = input("What would you like to do?" + f" (Valid commands: {valid_commands}). Reply with quit or cancel to exit: ") # This asks the user for input using the specified prompt and stores the input in a variable called user_input.
        user_input_upper = user_input.strip().upper() # This converts the user input to uppercase and removes any leading or trailing whitespace. This is done to make the user input case-insensitive and to remove any extra spaces that may have been entered by the user.
        if user_input_upper == "QUIT" or user_input_upper == "CANCEL": # This checks if the user input is "quit" or "cancel". If the user input is "quit" or "cancel", the program will exit the loop and end the program.
            print("Exiting the program. Goodbye!") # This prints a message to inform the user that the program is exiting.
            break # This breaks out of the loop and ends the program.

        elif user_input_upper in commands: # This checks if the user input is in the commands dictionary, which means the user input is a valid command. If the user input is a valid command, the program will call the corresponding function and pass in the holdings dictionary as an argument.
            commands[user_input_upper](holdings) # This calls the function that corresponds to the user input command and passes in the holdings dictionary as an argument. The function will then execute and update the holdings dictionary as necessary.

            if commands[user_input_upper] in (buy, sell, update_current_price): # This checks if the user input is in the commands dictionary and if the corresponding function is one of the valid functions where the data in the holdings dictionary is updated. If the user input is a one of those 3 valid commands, the program will call the corresponding function and pass in the holdings dictionary as an argument. After the function is executed, the program will save the updated holdings dictionary to the holdings.json file.
                save_holdings(holdings, HOLDINGS_FILEPATH) # This calls the save_holdings function and passes in the updated holdings dictionary and the file path of the holdings.json file. The function will save the updated holdings to the file.

        else: # This is the else statement that will execute if the user input is not a valid command. If the user input is not a valid command, the program will print a message to inform the user that the input is invalid and will prompt the user to enter a valid command.
            print("Invalid command. Please try again.") # This prints a message to inform the user that the input is invalid and prompts the user to enter a valid command.
            continue # This continues the loop and prompts the user to enter a valid command.
    
if __name__ == "__main__": # Only run the following code if this file is specified as the main program. This is done to prevent the code from being run when the file is imported as a module in another program.
    main() # This calls the main function to start the program. The main function will load the holdings from the holdings.json file, display a menu of options to the user, and execute the corresponding function based on the user's input.

    
    
    
    