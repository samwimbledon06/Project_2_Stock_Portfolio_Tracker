# Stock Portfolio Tracker

Stores current holdings in a stock portfolio and saves this to a JSON so holdings survive between runs

## Running the program

1. Clone the repository

```
git clone https://github.com/samwimbledon06/Project_2_Stock_Portfolio_Tracker.git
```

2. Change the directory of your bash terminal to the project root

```
cd Project_2_Stock_Portfolio_Tracker
```

3. Create a virtual environment to run the project in (a venv) using the command below

```
python -m venv .venv
```

4. Activate the virtual environment from your project root directory 

```
source .venv/Scripts/activate
```

5. Install the packages needed to run this program, found in requirements.txt

```
pip install -r requirements.txt
```

6. Run the program, executing the menu.py python file 

```
python menu.py
```

## Running the tests

From the project root directory, execute this command

```
pytest
```

## What can this project do?
The program allows the user to track stocks they buy, sell, update current price to, display a specific ticker and display the totals of a user's portfolio.

## Limitations
Currently, this project has to be run from the project root folder. There is no transaction history of the following:
- bought stocks 
- sold stocks 
- the date they were bought/sold
- the quantity of stock bought/sold 
- the share price that the stock was purchased at

There is no live price indication of each holding. The name of the ticker is only checked for the format and not whether the company exists.

## Ideas for version 2
Identify tickers that only exist on the London listing of stocks and not merely a stock that fits the format outlined. Add a transaction history of past stocks bought, sold. Provide a live price update to current stocks held in the stock portfolio tracker.