import json

from numpy import rint # Import the json module to handle JSON serialization and deserialization
from holding import Holding # Import the Holding class from the holding module
from menu import buy # Import the json module to handle JSON serialization and deserialization

def save_holdings(holdings, filepath):
    """
    Save the holdings to a file in JSON format.

    :param holdings: A dictionary containing the holdings data.
    :param filepath: The path to the file where the holdings will be saved.
    """
    holdings_to_save = [] # Create a list to hold the serialized holdings data
    for holding in holdings.values(): # This loops through each holding in the holdings dictionary.
        # Serialise the holding object to a dictionary by looking up its attributes and creating a new dictionary with the relevant data.
        holding_dict = {
            "ticker": holding.ticker, # Add the ticker symbol of the holding to the dictionary
            "date_bought": holding.date_bought, # Add the date the holding was bought to the dictionary
            "purchase_price": holding.purchase_price, # Add the purchase price of the holding to the dictionary
            "current_price": holding.current_price, # Add the current price of the holding to the dictionary
            "quantity": holding.quantity # Add the quantity of the holding to the dictionary
        }
        holdings_to_save.append(holding_dict) # Add the serialized holding dictionary to the list of holdings to save

    with open(filepath, "w") as file: # Open the specified file in write mode. File has the path specified by the filepath parameter.
        json.dump(holdings_to_save, file, indent=4) # This converts the list of holdings to a JSON string and writes it to the file. Each holding is represented as a JSON object, and the entire list is formatted with an indentation of 4 spaces for readability.

def load_holdings(filepath):
    """
    Load the holdings from a JSON file.

    :param filepath: The path to the file from which the holdings will be loaded.
    :return: A dictionary containing the loaded holdings data.
    """
    try:
        with open(filepath) as file: # Open the specified file in read mode and give it the alias file. The file has the path specified by the filepath parameter.
            holdings_data = json.load(file) # This reads the JSON data from the file and converts it into a Python object (in this case, a list of dictionaries).
    
    except FileNotFoundError: # This exception is raised if the file specified by the filepath parameter does not exist. If this happend, the finction will return an empty dicitionary.
        return {} # Return the empty dicitonary if th file is not found.

    holdings = {} # Create an empty dictionary to hold the loaded holdings data

    for holding_dict in holdings_data: # This loops through each holding dictionary in the list of holdings data that was loaded from the JSON file.
        ticker = holding_dict['ticker'] # This retreives the value associated with the 'ticker' key from the holding dictionary. If the key does not exist, it will return KeyError.
        date_bought = holding_dict['date_bought'] # This retrieves the value associated with the 'date_bought' key from the holding dicitionary. If the key does not exist, it will return KeyError.
        purchase_price = holding_dict['purchase_price'] # This retrieves the value associated with the 'purchase_price' key from the holding dictionary. If the key does not exist, it will return KeyError.
        quantity = holding_dict['quantity'] # This retrieves the value associated with the 'quantity' key from the holding dictionary. If the key does not exist, it will return KeyError.
        current_price = holding_dict['current_price'] # This retrieves the value associated with the 'current_price' key from the holding dictionary. If the key does not exist, it will return KeyError.

        holdings[ticker] = Holding(ticker, date_bought, purchase_price, quantity, current_price) # This creates a new Holding object using the retrieved values and adds it to the holdings dictionary with the ticker symbol as the key.

    return holdings # Return the dictionary containing the loaded holdings data to the caller of the function

if __name__ == "__main__":
    holdings = {
        "AAPL": Holding("AAPL", "2024-01-01", 100.00, 10, 110.00), # Create a sample holding for AAPL
        "MSFT": Holding("MSFT", "2024-01-02", 200.00, 5, 210.00), # Create a sample holding for MSFT
    }

    save_holdings(holdings, "test.json") # Call the save_holdings function to save the holdings to a file named "test.json"
    loaded_holdings = load_holdings("test.json") # Call the load_holdings function to load the holdings from the "test.json" file and print the result
    print(load_holdings("nope.json")) # This tests whether load_holdings functions handles an error smoothly
    print(loaded_holdings["AAPL"].gain_loss()) # Print the ticker symbol of the loaded AAPL holding
    print(loaded_holdings["MSFT"].current_price) # Print the market value of the loaded MSFT holding