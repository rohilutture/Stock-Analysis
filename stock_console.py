# Summary: This module contains the user interface and logic for a console-based version of the stock manager program.

from datetime import datetime
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart
from os import path
import stock_data


# Main Menu
def main_menu(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Stock Analyzer ---")
        print("1 - Manage Stocks (Add, Update, Delete, List)")
        print("2 - Add Daily Stock Data (Date, Price, Volume)")
        print("3 - Show Report")
        print("4 - Show Chart")
        print("5 - Manage Data (Save, Load, Retrieve)")
        print("0 - Exit Program")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","5","0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("Stock Analyzer ---")
            print("1 - Manage Stocks (Add, Update, Delete, List)")
            print("2 - Add Daily Stock Data (Date, Price, Volume)")
            print("3 - Show Report")
            print("4 - Show Chart")
            print("5 - Manage Data (Save, Load, Retrieve)")
            print("0 - Exit Program")
            option = input("Enter Menu Option: ")
        if option == "1":
            manage_stocks(stock_list)
        elif option == "2":
            add_stock_data(stock_list)
        elif option == "3":
            display_report(stock_list)
        elif option == "4":
            display_chart(stock_list)
        elif option == "5":
            manage_data(stock_list)
        else:
            clear_screen()
            print("Goodbye")


# Manage Stocks
def manage_stocks(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Stocks ---")
        print("1 - Add Stock")
        print("2 - Update Shares")
        print("3 - Delete Stock")
        print("4 - List Stocks")
        print("0 - Exit Manage Stocks")
        option = input("Enter Menu Option: ")
        while option not in ["1","2","3","4","0"]:
            clear_screen()
            print("*** Invalid Option - Try again ***")
            print("1 - Add Stock")
            print("2 - Update Shares")
            print("3 - Delete Stock")
            print("4 - List Stocks")
            print("0 - Exit Manage Stocks")
            option = input("Enter Menu Option: ")
        if option == "1":
            add_stock(stock_list)
        elif option == "2":
            update_shares(stock_list)
        elif option == "3":
            delete_stock(stock_list)
        elif option == "4":
            list_stocks(stock_list)
        else:
            print("Returning to Main Menu")


# Add new stock to track
def add_stock(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Add Stock ---")
        symbol = input("Enter Ticker Symbol: ").strip().upper()
        name = input("Enter Company Name: ").strip()
        try:
            shares = float(input("Enter Number of Shares: "))
        except:
            print("*** Invalid number of shares. Press Enter to try again.")
            input()
            continue

        stock_list.append(Stock(symbol, name, shares))

        print("Stock Added - Enter to Add Another Stock or 0 to Stop: ", end="")
        option = input().strip()


# Buy or Sell Shares Menu
def update_shares(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Update Shares ---")
        print("1 - Buy Shares")
        print("2 - Sell Shares")
        print("0 - Exit Update Shares")
        option = input("Enter Menu Option: ")
        while option not in ["1", "2", "0"]:
            print("*** Invalid Option - Try again ***")
            option = input("Enter Menu Option: ")
        if option == "1":
            buy_stock(stock_list)
        elif option == "2":
            sell_stock(stock_list)
        else:
            print("Returning to Manage Stocks")


# Buy Stocks (add to shares)
def buy_stock(stock_list):
    clear_screen()
    print("Buy Shares ---")
    if not stock_list:
        print("*** No stocks in list. Press Enter to continue.")
        input()
        return

    print("Stock List: [", end="")
    print(" ".join([s.symbol for s in stock_list]), end="")
    print(" ]")
    symbol = input("Which stock do you want to buy?: ").strip().upper()

    target = next((s for s in stock_list if s.symbol == symbol), None)
    if not target:
        print("*** Symbol not found. Press Enter to continue.")
        input()
        return

    try:
        qty = float(input("How many shares do you want to buy?: "))
    except:
        print("*** Invalid quantity. Press Enter to continue.")
        input()
        return

    target.buy(qty)
    print("Shares purchased. Press Enter to continue.")
    input()


# Sell Stocks (subtract from shares)
def sell_stock(stock_list):
    clear_screen()
    print("Sell Shares ---")
    if not stock_list:
        print("*** No stocks in list. Press Enter to continue.")
        input()
        return

    print("Stock List: [", end="")
    print(" ".join([s.symbol for s in stock_list]), end="")
    print(" ]")
    symbol = input("Which stock do you want to sell?: ").strip().upper()

    target = next((s for s in stock_list if s.symbol == symbol), None)
    if not target:
        print("*** Symbol not found. Press Enter to continue.")
        input()
        return

    try:
        qty = float(input("How many shares do you want to sell?: "))
    except:
        print("*** Invalid quantity. Press Enter to continue.")
        input()
        return

    target.sell(qty)
    print("Shares sold. Press Enter to continue.")
    input()


# Remove stock and all daily data
def delete_stock(stock_list):
    clear_screen()
    if not stock_list:
        print("*** No stocks to delete. Press Enter to continue.")
        input()
        return

    print("Delete Stock ---")
    print("Stock List: [", end="")
    print(" ".join([s.symbol for s in stock_list]), end="")
    print(" ]")
    symbol = input("Which stock do you want to delete?: ").strip().upper()

    idx = next((i for i, s in enumerate(stock_list) if s.symbol == symbol), None)
    if idx is None:
        print("*** Symbol not found. Press Enter to continue.")
        input()
        return

    stock_list.pop(idx)
    print("Stock deleted. Press Enter to continue.")
    input()


# List stocks being tracked
def list_stocks(stock_list):
    clear_screen()
    print("Stock List ----")
    print("SYMBOL      NAME                       SHARES")
    print("==============================================")
    for s in stock_list:
        print(f"{s.symbol:<10} {s.name:<25} {s.shares:>10.1f}")
    print("\nPress Enter to Continue ***", end="")
    input()


# Add Daily Stock Data
def add_stock_data(stock_list):
    clear_screen()
    if not stock_list:
        print("*** No stocks available. Press Enter to continue.")
        input()
        return

    print("Add Daily Stock Data ----")
    print("Stock List: [", end="")
    print(" ".join([s.symbol for s in stock_list]), end="")
    print(" ]")
    symbol = input("Which stock do you want to use?: ").strip().upper()
    target = next((s for s in stock_list if s.symbol == symbol), None)

    if not target:
        print("*** Symbol not found. Press Enter to continue.")
        input()
        return

    print(f"Ready to add data for:  {target.symbol}")
    print("Enter Data Separated by Commas - Do Not use Spaces")
    print("Enter a Blank Line to Quit")
    print("Enter Date,Price,Volume")
    print("Example: 8/28/20,47.85,10550")

    while True:
        line = input("Enter Date,Price,Volume: ").strip()
        if line == "":
            break

        try:
            date_str, price_str, volume_str = [p.strip() for p in line.split(",")]
            dd = DailyData(datetime.strptime(date_str, "%m/%d/%y"),
                           float(price_str),
                           float(volume_str))
            target.add_data(dd)
        except Exception as e:
            print(f"*** Invalid row: {e}")
            continue

    print("Data entry complete. Press Enter to continue.")
    input()


# Display Report for All Stocks
def display_report(stock_data_list):
    clear_screen()
    print("Stock Report ---")
    for stock in stock_data_list:
        print(f"Report for:  {stock.symbol} {stock.name}")
        print(f"Shares:  {stock.shares}")
        if len(stock.DataList) == 0:
            print("*** No daily history.")
        else:
            print("- Date -       - Price -   - Volume -")
            print("=====================================")
            for d in stock.DataList:
                print(f"{d.date.strftime('%m/%d/%y'):>10}   ${d.close:0,.2f}   {int(d.volume)}")
        print()
    print("--- Report Complete ---")
    input("Press Enter to Continue")


# Display Chart
def display_chart(stock_list):
    if not stock_list:
        print("*** No stocks available. Press Enter to continue.")
        input()
        return

    print("Stock List: [", end="")
    print(" ".join([s.symbol for s in stock_list]), end="")
    print(" ]")
    symbol = input("Which stock do you want to chart?: ").strip().upper()
    try:
        display_stock_chart(stock_list, symbol)
    except Exception as e:
        print(f"*** Unable to display chart: {e}")
        input()


# Manage Data Menu
def manage_data(stock_list):
    option = ""
    while option != "0":
        clear_screen()
        print("Manage Data ---")
        print("1 - Save Data to Database")
        print("2 - Load Data from Database")
        print("3 - Retrieve Data from Web")
        print("4 - Import from CSV File")
        print("0 - Exit Manage Data")
        option = input("Enter Menu Option: ")
        while option not in ["1", "2", "3", "4", "0"]:
            print("*** Invalid Option - Try again ***")
            option = input("Enter Menu Option: ")

        if option == "1":
            stock_data.save_stock_data(stock_list)
            print("---- Data Saved ----")
            input("Press Enter to Continue")
        elif option == "2":
            stock_data.load_stock_data(stock_list)
            print("---- Data Loaded from Database ----")
            input("Press Enter to Continue")
        elif option == "3":
            retrieve_from_web(stock_list)
        elif option == "4":
            import_csv(stock_list)


# Get stock price and volume history from Yahoo! Finance using Web Scraping
def retrieve_from_web(stock_list):
    clear_screen()
    print("Retrieving Stock Data from Yahoo! Finance ---")
    print("This will retrieve data from all stocks in your stock list.")
    start = input("Enter starting date: (MM/DD/YY): ").strip()
    end = input("Enter ending date: (MM/DD/YY): ").strip()
    try:
        count = stock_data.retrieve_stock_web(start, end, stock_list)
        print(f"Records Retrieved:  {count}")
    except Exception as e:
        print(f"*** Error retrieving data: {e}")
    input("Press Enter to Continue")


# Import stock price and volume history from Yahoo! Finance using CSV Import
def import_csv(stock_list):
    clear_screen()
    if not stock_list:
        print("*** No stocks available. Press Enter to continue.")
        input()
        return

    print("Import from CSV File ---")
    print("Stock List: [", end="")
    print(" ".join([s.symbol for s in stock_list]), end="")
    print(" ]")
    symbol = input("Enter Symbol: ").strip().upper()
    filename = input("Enter full path to CSV file: ").strip()

    try:
        stock_data.import_stock_web_csv(stock_list, symbol, filename)
        print("Import Complete")
    except Exception as e:
        print(f"*** Import failed: {e}")
    input("Press Enter to Continue")


# Begin program
def main():
    # check for database, create if not exists
    if path.exists("stocks.db") is False:
        stock_data.create_database()
    stock_list = []
    main_menu(stock_list)


# Program Starts Here
if __name__ == "__main__":
    # execute only if run as a stand-alone script
    main()
