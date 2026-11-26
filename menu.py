from validators import convert_valid_input_to_float, validate_ticker_input, validate_date_input # This imports the validate_date_input, validate_ticker_input and convert_valid_input_to_float functions from the validators module.
from holding import Holding # This imports the Holding class from the holding module.
import math # This imports the math module/library so I can use isclose function to check whether a quantity subtraction between two floats is close to one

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

    if math.isclose(quantity_remaining, 0, abs_tol=1e-9): # This checks that the quantity remaining for the stock sold is virtually zero (with a tolerance for closeness to zero being 1e-9). If the quanitty remaining for the stock sold is virtually zero, so close to zero (due to floating point precision) then the holding from the dictionary is removed because all the stock was sold
        holdings.pop(ticker) # This removes the ticker holding object keyed by the ticker from the holdings dictionary and returns the holding object remvoed back to the user
        print(f"Selling all stock from the {ticker} holding and removing the {ticker} holding from your portfolio") # This prints an error message saying that all the stock from the holding has been sold and so the holding has been removed

    else:
        holdings[ticker].quantity = quantity_remaining
        print(f"Selling {quantity} shares of stock from the {ticker} holding. This means the {ticker} holding now has {quantity_remaining} shares.")
    
    print(holdings) # This prints the updated holdings dictionary in the portfolio.

if __name__ == "__main__": # Only run the following code if this file is specified as the main program. This is done to prevent the code from being run when the file is imported as a module in another program.
    # print(ask_for_user_input("Please enter a ticker symbol: ", validate_ticker_input, "Invalid ticker symbol. Please try again.")) # This calls the ask_for_user_input function and passes in a prompt for the user to enter a ticker symbol. The function will keep asking for input until the user provides a valid input or chooses to quit.

    # print(ask_for_user_input("What is the name of the ticker symbol: ", validate_ticker_input, "Invalid ticker symbol. Please try again.")) # This calls the ask_for_user_input function and passes in a prompt for the user to enter a purchase price. The function will keep asking for input until the user provides a valid input or chooses to quit.

    holdings = {} # This initializes an empty dictionary to store the holdings in the portfolio.
    buy(holdings) # This calls the buy function and passes in the holdings dictionary. The function will ask the user for input to buy a stock and add it to the portfolio. The updated holdings dictionary will be returned and stored in the variable called holdings.
    # print(holdings["AAPL"].quantity, holdings["AAPL"].purchase_price, holdings["AAPL"].date_bought) # This prints the updated holdings dictionary in the portfolio.
    sell(holdings) # This calls the sell function and passes in the holdings dictionary. The function will ask the user for input to sell a stock and remove it from the portfolio. The updated holdings dictionary will be returned and stored in the variable called holdings.
