# Summary: This module contains the user interface and logic for a graphical user interface version of the stock manager program.

from datetime import datetime
from os import path
from tkinter import *
from tkinter import ttk
from tkinter import messagebox, simpledialog, filedialog
import stock_data
from stock_class import Stock, DailyData
from utilities import clear_screen, display_stock_chart, sortStocks, sortDailyData


class StockApp:
    def __init__(self):
        self.stock_list = []

        # Create database if missing
        if path.exists("stocks.db") == False:
            stock_data.create_database()

        # Create main window
        self.root = Tk()
        self.root.title("Stock Manager")

        # ------------------ MENU BAR ------------------
        self.menubar = Menu(self.root)

        # ----- File Menu -----
        filemenu = Menu(self.menubar, tearoff=0)
        filemenu.add_command(label="Load Data", command=self.load)
        filemenu.add_command(label="Save Data", command=self.save)
        filemenu.add_separator()
        filemenu.add_command(label="Exit", command=self.root.destroy)
        self.menubar.add_cascade(label="File", menu=filemenu)

        # ----- Web Menu -----
        webmenu = Menu(self.menubar, tearoff=0)
        webmenu.add_command(label="Scrape Data from Yahoo! Finance...", command=self.scrape_web_data)
        webmenu.add_command(label="Import CSV From Yahoo! Finance...", command=self.importCSV_web_data)
        self.menubar.add_cascade(label="Web", menu=webmenu)

        # ----- Chart Menu -----
        chartmenu = Menu(self.menubar, tearoff=0)
        chartmenu.add_command(label="Display Chart", command=self.display_chart)
        self.menubar.add_cascade(label="Chart", menu=chartmenu)

        self.root.config(menu=self.menubar)

        # ------------------ MAIN LAYOUT ------------------
        mainframe = ttk.Frame(self.root, padding=6)
        mainframe.grid(row=0, column=0, sticky=(N, S, E, W))
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)

        # Left side: Stock list
        leftframe = ttk.Frame(mainframe, padding=(0, 0, 6, 0))
        leftframe.grid(row=0, column=0, sticky=(N, S))

        ttk.Label(leftframe, text="Stocks").grid(row=0, column=0, sticky=W)
        self.stockList = Listbox(leftframe, height=15, exportselection=False)
        self.stockList.grid(row=1, column=0, sticky=(N, S))
        self.stockList.bind("<<ListboxSelect>>", self.update_data)

        # Right side frame
        rightframe = ttk.Frame(mainframe, padding=6)
        rightframe.grid(row=0, column=1, sticky=(N, S, E, W))
        mainframe.columnconfigure(1, weight=1)
        mainframe.rowconfigure(0, weight=1)

        # Heading label
        self.headingLabel = ttk.Label(rightframe, text="No stock selected")
        self.headingLabel.grid(row=0, column=0, sticky=W)

        # Notebook tabs
        self.tabs = ttk.Notebook(rightframe)
        self.tabs.grid(row=1, column=0, sticky=(N, S, E, W))
        rightframe.rowconfigure(1, weight=1)
        rightframe.columnconfigure(0, weight=1)

        # Tabs
        self.mainTab = ttk.Frame(self.tabs, padding=6)
        self.historyTab = ttk.Frame(self.tabs, padding=6)
        self.reportTab = ttk.Frame(self.tabs, padding=6)

        self.tabs.add(self.mainTab, text="Main")
        self.tabs.add(self.historyTab, text="History")
        self.tabs.add(self.reportTab, text="Report")

        # ------------------ MAIN TAB ------------------
        add_group = ttk.Labelframe(self.mainTab, text="Add Stock", padding=6)
        add_group.grid(row=0, column=0, sticky=(W, E))

        ttk.Label(add_group, text="Symbol:").grid(row=0, column=0, sticky=E)
        ttk.Label(add_group, text="Name:").grid(row=0, column=2, sticky=E)
        ttk.Label(add_group, text="Shares:").grid(row=0, column=4, sticky=E)

        self.addSymbolEntry = ttk.Entry(add_group, width=10)
        self.addNameEntry = ttk.Entry(add_group, width=25)
        self.addSharesEntry = ttk.Entry(add_group, width=10)

        self.addSymbolEntry.grid(row=0, column=1, padx=4)
        self.addNameEntry.grid(row=0, column=3, padx=4)
        self.addSharesEntry.grid(row=0, column=5, padx=4)

        ttk.Button(add_group, text="Add", command=self.add_stock).grid(row=0, column=6, padx=6)

        # Update shares
        update_group = ttk.Labelframe(self.mainTab, text="Update Shares", padding=6)
        update_group.grid(row=1, column=0, sticky=(W, E), pady=8)

        ttk.Label(update_group, text="Shares:").grid(row=0, column=0, sticky=E)
        self.updateSharesEntry = ttk.Entry(update_group, width=10)
        self.updateSharesEntry.grid(row=0, column=1, padx=4)

        ttk.Button(update_group, text="Buy", command=self.buy_shares).grid(row=0, column=2, padx=4)
        ttk.Button(update_group, text="Sell", command=self.sell_shares).grid(row=0, column=3, padx=4)
        ttk.Button(update_group, text="Delete Stock", command=self.delete_stock).grid(row=0, column=4, padx=10)

        # ------------------ HISTORY TAB ------------------
        self.dailyDataList = Text(self.historyTab, width=60, height=20)
        self.dailyDataList.grid(row=0, column=0, sticky=(N, S, E, W))
        self.historyTab.rowconfigure(0, weight=1)
        self.historyTab.columnconfigure(0, weight=1)

        # ------------------ REPORT TAB ------------------
        self.stockReport = Text(self.reportTab, width=60, height=20)
        self.stockReport.grid(row=0, column=0, sticky=(N, S, E, W))
        self.reportTab.rowconfigure(0, weight=1)
        self.reportTab.columnconfigure(0, weight=1)

        # Run GUI loop
        self.root.mainloop()

    # ===================================================
    # FUNCTIONALITY
    # ===================================================

    # Load data from DB
    def load(self):
        self.stockList.delete(0, END)
        stock_data.load_stock_data(self.stock_list)
        sortStocks(self.stock_list)
        for stock in self.stock_list:
            self.stockList.insert(END, stock.symbol)
        messagebox.showinfo("Load Data", "Data Loaded")

    # Save data to DB
    def save(self):
        stock_data.save_stock_data(self.stock_list)
        messagebox.showinfo("Save Data", "Data Saved")

    # Update right side panels
    def update_data(self, evt):
        self.display_stock_data()

    # Display history + report for selected stock
    def display_stock_data(self):
        if not self.stockList.curselection():
            return

        symbol = self.stockList.get(self.stockList.curselection())

        for stock in self.stock_list:
            if stock.symbol == symbol:
                self.headingLabel["text"] = f"{stock.name} - {stock.shares} Shares"

                self.dailyDataList.delete("1.0", END)
                self.stockReport.delete("1.0", END)

                # History
                self.dailyDataList.insert(END, "- Date -   - Price -   - Volume -\n")
                self.dailyDataList.insert(END, "=================================\n")
                for d in stock.DataList:
                    row = f"{d.date.strftime('%m/%d/%y')}   ${d.close:0,.2f}   {int(d.volume)}\n"
                    self.dailyDataList.insert(END, row)

                # Report
                self.stockReport.insert(END, f"Report for:  {stock.symbol} {stock.name}\n")
                self.stockReport.insert(END, f"Shares:  {stock.shares}\n")

                if len(stock.DataList) == 0:
                    self.stockReport.insert(END, "*** No daily history.\n")
                else:
                    self.stockReport.insert(END, "- Date -   - Price -   - Volume -\n")
                    self.stockReport.insert(END, "=================================\n")
                    for d in stock.DataList:
                        row = f"{d.date.strftime('%m/%d/%y')}   ${d.close:0,.2f}   {int(d.volume)}\n"
                        self.stockReport.insert(END, row)

    # Add stock
    def add_stock(self):
        try:
            symbol = self.addSymbolEntry.get().strip().upper()
            name = self.addNameEntry.get().strip()
            shares = float(self.addSharesEntry.get())
        except:
            messagebox.showerror("Invalid Input", "Enter valid Symbol, Name, Shares.")
            return

        new_stock = Stock(symbol, name, shares)
        self.stock_list.append(new_stock)
        self.stockList.insert(END, symbol)

        self.addSymbolEntry.delete(0, END)
        self.addNameEntry.delete(0, END)
        self.addSharesEntry.delete(0, END)

    # Buy shares
    def buy_shares(self):
        if not self.stockList.curselection():
            messagebox.showinfo("Select Stock", "Please select a stock first.")
            return

        symbol = self.stockList.get(self.stockList.curselection())

        try:
            qty = float(self.updateSharesEntry.get())
        except:
            messagebox.showerror("Invalid Input", "Enter a numeric value.")
            return

        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.buy(qty)

        self.updateSharesEntry.delete(0, END)
        messagebox.showinfo("Buy Shares", "Shares Purchased")
        self.display_stock_data()

    # Sell shares
    def sell_shares(self):
        if not self.stockList.curselection():
            messagebox.showinfo("Select Stock", "Please select a stock first.")
            return

        symbol = self.stockList.get(self.stockList.curselection())

        try:
            qty = float(self.updateSharesEntry.get())
        except:
            messagebox.showerror("Invalid Input", "Enter a numeric value.")
            return

        for stock in self.stock_list:
            if stock.symbol == symbol:
                stock.sell(qty)

        self.updateSharesEntry.delete(0, END)
        messagebox.showinfo("Sell Shares", "Shares Sold")
        self.display_stock_data()

    # Delete stock
    def delete_stock(self):
        if not self.stockList.curselection():
            messagebox.showinfo("Select Stock", "Please select a stock first.")
            return

        symbol = self.stockList.get(self.stockList.curselection())

        idx = next((i for i, s in enumerate(self.stock_list) if s.symbol == symbol), None)
        if idx is None:
            return

        del self.stock_list[idx]
        self.stockList.delete(self.stockList.curselection())

        self.headingLabel["text"] = "No stock selected"
        self.dailyDataList.delete("1.0", END)
        self.stockReport.delete("1.0", END)

        messagebox.showinfo("Delete Stock", "Stock deleted")

    # Scrape web data
    def scrape_web_data(self):
        dateFrom = simpledialog.askstring("Starting Date", "Enter Starting Date (m/d/yy)")
        dateTo = simpledialog.askstring("Ending Date", "Enter Ending Date (m/d/yy)")

        if not dateFrom or not dateTo:
            return

        try:
            stock_data.retrieve_stock_web(dateFrom, dateTo, self.stock_list)
            sortDailyData(self.stock_list)
        except Exception as e:
            messagebox.showerror("Error", f"Cannot Get Data from Web\n{e}")
            return

        self.display_stock_data()
        messagebox.showinfo("Get Data From Web", "Data Retrieved")

    # Import CSV
    def importCSV_web_data(self):
        if not self.stockList.curselection():
            messagebox.showinfo("Select Stock", "Please select a stock first.")
            return

        symbol = self.stockList.get(self.stockList.curselection())

        filename = filedialog.askopenfilename(
            title="Select " + symbol + " CSV File",
            filetypes=[("Yahoo Finance CSV", "*.csv")]
        )

        if filename:
            stock_data.import_stock_web_csv(self.stock_list, symbol, filename)
            sortDailyData(self.stock_list)
            self.display_stock_data()
            messagebox.showinfo("Import Complete", symbol + " Import Complete")

    # Display chart
    def display_chart(self):
        if not self.stockList.curselection():
            messagebox.showinfo("Select Stock", "Please choose a stock.")
            return

        symbol = self.stockList.get(self.stockList.curselection())
        display_stock_chart(self.stock_list, symbol)


def main():
    StockApp()


if __name__ == "__main__":
    main()
