from fileinput import filename

import pandas as pd #for data manipulation and managing big data https://pandas.pydata.org/
import os
import ast

from PySide6.QtWidgets import QApplication, QFileDialog, QMainWindow, QTableView, QLabel, QHeaderView, QVBoxLayout, QWidget
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile, QIODevice
from PySide6.QtGui import QStandardItemModel, QStandardItem

from APIs.Trading212_api import Trading

""" Finance Tracker App - Main.py"""

""" for Testing of XML file validity, run test.py to check if the XML is valid and can be loaded into the app """

class Ui:
    def __init__(self):       
        self.trading = Trading()

        self.current_file = None
        self.logic = Logic()

        ##SETUP FOR DESIGNER APP FORM##
        loader = QUiLoader()

        base_dir = os.path.dirname(os.path.abspath(__file__))

        ui_path = os.path.join(base_dir, "Front_ui.ui")

        ui_file = QFile(ui_path)

        if not ui_file.open(QIODevice.OpenModeFlag.ReadOnly):
            raise FileNotFoundError(f"Could not open UI file: {ui_path}")

        self.window = loader.load(ui_file)
        ui_file.close()

        if self.window is None:
            raise RuntimeError(f"Failed to load UI file: {ui_path}")

        ##Default loading file named csv
        self.logic.read_file()
        self.display_df()
        self.balance_checker()

        self.window.tbl_trans_log.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch) #makes table columns stretch to fit window size

        self.window.tbl_trans_log.hide() #hides transaction logs by default
        
        ## connecting buttons to logic ##
        self.window.btn_load.clicked.connect(self.load_file) # load new file button

        self.window.btn_add.clicked.connect(self.add_transaction) # add new transaction button

        self.window.btn_sort.clicked.connect(self.load_trade_file) # sort transactions button (currently just reloads file) NOT NEEDED, TABLE ALLOWS SORTING BY CLICKING COLUMN HEADERS

        self.window.btn_overview.clicked.connect(self.show_overview) #financial overview button hsows table with all transactions

        self.window.btn_delete.clicked.connect(self.delete_file) #delete current logs button

        self.window.btn_save.clicked.connect(self.save_file) #Update file button (saves changes made to the transaction log)

        self.window.btn_test.clicked.connect(self.test_load_api) #test button for testing purposes

    ## HELPER METHODS ##

    def reset(self):#resets wigets etc to look same/similar to how it was originally
        #reset transaction table
        self.window.tbl_trans_log.setModel(None)
        #reset labels
        self.window.lbl_balance.setText(f"Balance: £0.00")
        self.window.lbl_incoming.setText(f"Income: £0.00")
        self.window.lbl_outgoing.setText(f"Outgoing: £0.00")

    def balance_checker(self): #checks if balance is negative and changes label colours + updates labels accordingly
        income, spent, balance = self.logic.get_balance()
        if balance < 0:
            self.window.lbl_balance.setStyleSheet("color: #E74C3C;") # red
        else:
            self.window.lbl_balance.setStyleSheet("color: #27AE60;") # green

        self.window.lbl_balance.setText(f"Balance: £{balance:.2f}")
        self.window.lbl_incoming.setText(f"Income: £{income:.2f}")
        self.window.lbl_outgoing.setText(f"Outgoing: £{spent:.2f}")            

    ## methods calling logic ##
    def load_trade_file(self):
        self.reset()
        file_name, _ = QFileDialog.getOpenFileName(self.window, "Open CSV", "")
        if file_name:
            self.current_file = file_name
            self.logic.read_file(file_name)  # Pass to logic class
            self.display_df()

    def load_file(self): # LOOK AT LOGIC FOR LOADING OTHER FILES
        self.reset()
        file_name, _ = QFileDialog.getOpenFileName(self.window, "Open CSV", "")
        if file_name:
            self.current_file = file_name
            self.logic.read_file(file_name)  # Pass to logic class
            self.display_df()

            self.balance_checker()

    def add_transaction(self): #LOOK AT LOGIC FOR ADDING TRANSACTION
        file_name, _ = QFileDialog.getOpenFileName(self.window, "Open CSV", "")
        if file_name:
            self.current_file = file_name

            self.logic.concat_file(file_name) # Pass to Logic class tp combine files
            self.display_df() # refreshes table
            self.balance_checker() # refreshes values


    def delete_file(self): ##CALLS DELETE LOGIC
        self.logic.delete_all_transactions(self.current_file)
        self.reset()

    def show_overview(self): 
        self.window.tbl_trans_log.show() # un-hides transaction table

    def display_df(self): # Displays the transaction log saved as the main_file.csv
        df = self.logic.get_df()
        if df is None:
            return
        model = QStandardItemModel()
        model.setColumnCount(len(df.columns)) #setting columns 
        model.setHorizontalHeaderLabels(df.columns.tolist()) #setting column names

        for row in df.itertuples(index=False): #makes each row act as an item
            items = [QStandardItem(str(field)) for field in row]
            model.appendRow(items)

        self.window.tbl_trans_log.setModel(model)
        self.window.tbl_trans_log.setSelectionBehavior(QTableView.SelectRows)
    
    def save_file(self): #LOOK AT SAVE_CSV
        if self.logic.save_csv():
            print("File saved successfully!")
        else:
            print("No file loaded or error saving file.")

    def test_load_api(self):
        #API TEST
        trade_bal = self.trading.get_investments() #returns a list
        #trade_bal = [ast.literal_eval(item) for item in trade_bal]
        df = pd.DataFrame(trade_bal) # convert list to a Dataframe 
        df.to_csv("Data/TradingBalance.csv", index=False) #Save dataframe as a Csv file
        #self.load_trade_file(trade_bal)


class Logic:
    def __init__(self, csv=None):
        self.df = None

        base_dir = os.path.dirname(os.path.abspath(__file__))
        self.filename = os.path.join(base_dir, "Data", "main_file.csv")

    #### PAGE CREATION / FORMATTING METHODS ####    
        
    def get_df(self): #retrieves df to display
        return self.df   
    
    def get_balance(self):
        # Method to calculate balance, also gives total income and total expenses for the overview
        if self.df is None:
            return 0.00
        self.df.sort_values(by="Date", ascending=False, inplace=True)

        #SMALLTEST TRUE BALANCE = 164.95 - (30.67 + 94.87 + 53.0 + 77.75) = -91.34 
        spent = self.df.loc[self.df["Type"] == "out", "Amount"].sum() #Total expenses
        income = self.df.loc[self.df["Type"] == "in", "Amount"].sum() #Total income

        balance = round((income - spent), 2) 

        return income, spent, balance

    #### BUTTON LOGIC ####

    #LOAD NEW FILE BUTTON
    def read_file(self, filename = None): #reads new file containing transaction details 
        print("reading file")
        if filename is not None:
            try:
                df = pd.read_csv(filename, encoding="ISO-8859-1")
            except FileNotFoundError:
                print(f"{filename} not found")
        else:
            try:
                df = pd.read_csv(self.filename, encoding="ISO-8859-1")
            except FileNotFoundError:
                print(f"{self.filename} not found")

        if 'Amount' in df.columns:
            df['Amount'] = df['Amount'].round(2)
        self.df = df

        if 'Date' in df.columns:
            self.df["Date"] = pd.to_datetime(self.df["Date"], errors="coerce")
            self.df = self.df.dropna(subset=["Date"])  # remove rows with invalid dates
            self.df = self.df.sort_values(by="Date", ascending=False)  # newest first   

    #UPDATE FILE BUTTON
    def save_csv(self):
        if self.df is not None: #checking dataframe isnt empty
            self.df.to_csv(self.filename, index=False)
            print(f"Data saved to {self.filename}")

    #DELETE CURRENT LOGS BUTTON 
    def delete_all_transactions(self, filename): #wipes transaction records
        #currently deletes entire file (in future change to certain logs etc) OR have different buttons depending on what u want to do
        if os.path.exists(str(filename)):
            os.remove(filename)
        self.save_csv()

    #ADD TRANSACTION BUTTON
    def concat_file(self, filename): #adds new transaction to the main_file.csv
        #Checks file being combines exists
        if not os.path.exists(filename):
                print(f"{filename} not found")
                return

        #turns target file to a dataframe
        new_df = pd.read_csv(filename, encoding="ISO-8859-1")
        
        if self.df is None:
            self.df = new_df # If no main file exists this file becomes it
        else:
            self.df = pd.concat([self.df, new_df], ignore_index=True) # concat target file to main

        self.df["Date"] = pd.to_datetime(self.df["Date"], errors="coerce") 
        self.df = self.df.dropna(subset=["Date"])  # remove rows with invalid dates
        self.df = self.df.sort_values(by="Date", ascending=False)  # newest first  

        self.save_csv() #updates file
                
app = QApplication([]) 

#Show the window
app_logic = Ui()
app_logic.window.show()
app.exec()