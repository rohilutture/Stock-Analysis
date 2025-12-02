# Helper Functions

import matplotlib.pyplot as plt
from matplotlib.dates import DateFormatter
from os import system, name

# Function to Clear the Screen
def clear_screen():
    if name == "nt":  # User is running Windows
        _ = system("cls")
    else:  # User is running Linux or Mac
        _ = system("clear")


# Function to sort the stock list (alphabetical)
def sortStocks(stock_list):
    """Sorts the stock list in-place alphabetically by ticker symbol (case-insensitive)."""
    if not stock_list:
        return
    stock_list.sort(key=lambda s: (s.symbol or "").upper())


# Function to sort the daily stock data (oldest to newest) for all stocks
def sortDailyData(stock_list):
    """Sort each stock's DataList in-place by date (oldest to newest)."""
    if not stock_list:
        return
    for stock in stock_list:
        if getattr(stock, "DataList", None):
            stock.DataList.sort(key=lambda d: d.date)


# Function to create stock chart
def display_stock_chart(stock_list, symbol):
    """Display a simple price-over-time chart for the given symbol from the stock_list."""
    # Find the stock by symbol
    target = None
    for s in stock_list:
        if s.symbol == symbol:
            target = s
            break

    if target is None:
        raise ValueError(f"Symbol {symbol} not found in stock list.")
    if not target.DataList:
        raise ValueError(f"No history available for {symbol}.")

    # Prepare data
    dates = [d.date for d in target.DataList]
    prices = [d.close for d in target.DataList]

    # Plot
    plt.figure()
    plt.plot(dates, prices)
    plt.title(target.name if getattr(target, "name", None) else symbol)
    plt.xlabel("Date")
    plt.ylabel("Price")

    # Format dates on x-axis
    ax = plt.gca()
    ax.xaxis.set_major_formatter(DateFormatter("%Y-%m-%d"))
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    plt.show()
