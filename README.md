# Stock Analysis Tool

This is a Python-based Stock Analysis tool that provides both a Graphical User Interface (GUI) and a Console interface for managing a portfolio of stocks, tracking daily data, and generating reports and charts.

## Features

- **Manage Stocks**: Add, update, delete, and list stocks in your portfolio.
- **Track Shares**: Buy and sell shares to update your holdings.
- **Daily Data**: Add daily stock data (Date, Price, Volume) manually or retrieve it from the web.
- **Web Scraping**: Retrieve historical stock data from Yahoo! Finance using Selenium.
- **Import Data**: Import historical data from Yahoo! Finance CSV files.
- **Reporting**: View stock reports including share counts and daily history.
- **Charting**: Visualize stock price history with charts (requires Matplotlib).
- **Data Persistence**: All data is stored in a local SQLite database (`stocks.db`).

## Prerequisites

- **Python 3.x**
- **Google Chrome** (for web scraping features)
- **ChromeDriver** (compatible with your installed Chrome version)

## Installation

1.  **Clone the repository** (if applicable) or download the source code.

2.  **Install the required Python packages**:

    It is recommended to use a virtual environment.

    ```bash
    pip install -r requirements.txt
    ```

    The `requirements.txt` file includes:
    - `beautifulsoup4`
    - `matplotlib`
    - `selenium`

3.  **Setup ChromeDriver**:
    - Download the ChromeDriver that matches your Chrome browser version from [here](https://chromedriver.chromium.org/downloads).
    - Ensure `chromedriver` is in your system's PATH.

## Usage

### Running the Application

The main entry point for the application is `stocks.py`. By default, it launches the GUI version.

```bash
python stocks.py
```

### GUI Interface

- **File Menu**: Load/Save data, Exit.
- **Web Menu**: Scrape data from Yahoo! Finance or Import CSV.
- **Chart Menu**: Display charts for selected stocks.
- **Main Tab**: Add stocks, update shares (Buy/Sell), delete stocks.
- **History Tab**: View daily price/volume history.
- **Report Tab**: View a summary report.

### Console Interface

To use the console interface, you need to modify `stocks.py`:

1.  Open `stocks.py` in a text editor.
2.  Uncomment `stock_console.main()` and comment out `stock_GUI.main()`.

    ```python
    def main():
        #For Console Version
        stock_console.main()

        #For GUI Version
        #stock_GUI.main()
        return
    ```
3.  Run the script again: `python stocks.py`

## File Structure

- `stocks.py`: Main entry point.
- `stock_GUI.py`: Implementation of the GUI using Tkinter.
- `stock_console.py`: Implementation of the Console interface.
- `stock_class.py`: Class definitions for `Stock` and `DailyData`.
- `stock_data.py`: Data management (database operations, web scraping, CSV import).
- `utilities.py`: Helper functions (charts, clearing screen).
- `stocks.db`: SQLite database file (created automatically if not present).

## Troubleshooting

- **Chrome Driver Not Found**: Ensure you have installed ChromeDriver and it is in your PATH. The web scraping feature relies on this.
- **Matplotlib Errors**: If charts don't display, ensure `matplotlib` is correctly installed.

## License

[Add License Information Here]
