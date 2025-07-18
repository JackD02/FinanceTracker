import pandas as pd #for data manipulation and managing big data https://pandas.pydata.org/
import matplotlib #for creating graphs https://matplotlib.org/
from matplotlib.figure import Figure #for creating graphs https://matplotlib.org/
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg #for creating graphs https://matplotlib.org/
import os

from PySide6.QtWidgets import QApplication, QFileDialog, QMainWindow, QTableView, QLabel
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile
from PySide6.QtGui import QStandardItemModel, QStandardItem

class Ui:
    def __init__(self):       
        self.current_file = None
        self.logic = Logic()

        ##SETUP FOR DESIGNER APP FORM##
        loader = QUiLoader()
        ui_file = QFile("Front_ui.ui")
        ui_file.open(QFile.ReadOnly)
        self.window = loader.load(ui_file)
        ui_file.close()

        ##Default loading file named csv
        self.logic.read_file()
        self.display_df()
        balance = self.logic.get_balance()
        self.window.lbl_balance.setText(f"Balance: £{balance:.2f}")

        ## connecting buttons to logic ##
        self.window.btn_load.clicked.connect(self.load_file)

        self.window.btn_sort.clicked.connect(self.load_file)

        self.window.btn_overview.clicked.connect(self.show_overview)

        self.window.btn_delete.clicked.connect(self.delete_file)

        self.window.btn_save.clicked.connect(self.save_file)


    ##HELPER METHODS
    def reset(self):#resets wigets etc to look same/similar to how it was originally
        #reset transaction table
        self.window.tbl_trans_log.setModel(None)
        #reset labels
        self.window.lbl_balance.setText(f"Balance: £0.00")


    ## methods calling logic ##
    def load_file(self): # LOOK AT LOGIC FOR LOADING OTHER FILES
        file_name, _ = QFileDialog.getOpenFileName(self.window, "Open CSV", "")
        if file_name:
            self.current_file = file_name
            print(self.current_file)
            print(file_name)
            self.logic.read_file(file_name)  # Pass to logic class
            self.display_df()

            balance = self.logic.get_balance()
            self.window.lbl_balance.setText(f"Balance: £{balance:.2f}")

    def delete_file(self):
        self.logic.delete_all_transactions(self.current_file)
        self.reset()

    def show_overview(self):
        self.logic.get_balance()

    def display_df(self):
        df = self.logic.get_df()
        if df is None:
            return
        model = QStandardItemModel()
        model.setColumnCount(len(df.columns))
        model.setHorizontalHeaderLabels(df.columns.tolist())

        for row in df.itertuples(index=False):
            items = [QStandardItem(str(field)) for field in row]
            model.appendRow(items)

        self.window.tbl_trans_log.setModel(model)
        self.window.tbl_trans_log.setSelectionBehavior(QTableView.SelectRows)
    
    def save_file(self):
        if self.logic.save_csv():
            print("File saved successfully!")
        else:
            print("No file loaded or error saving file.")

class Logic:
    def __init__(self, csv=None):
        self.df = None
        self.filename = "main_file.csv"

    def read_file(self, filename = None): #reads new file containing transaction details 
        if filename is not None:
            try:
                df = pd.read_csv(filename)
            except FileNotFoundError:
                print(f"{filename} not found")
        else:
            try:
                df = pd.read_csv(self.filename)
            except FileNotFoundError:
                print(f"{self.filename} not found")
                
        if 'Amount' in df.columns:
            df['Amount'] = df['Amount'].round(2)
        self.df = df

    def save_file(self):
        if self.df is not None:
            self.df.to_csv(self.filename, index=False)
            print(f"Data saved to {self.filename}")
        

    def get_df(self):
        return self.df   
     
    def delete_all_transactions(self, filename): #wipes transaction records
        #currently deletes entire file (in future change to certain logs etc)
        if os.path.exists(filename):
            os.remove(filename)
            print("File Deleted!")
        else: print("File Not Found!")

    def get_balance(self):
        if self.df is None:
            return 0.0
        income = self.df.loc[self.df['Type'] == 'in', 'Amount'].sum()
        expenses = self.df.loc[self.df['Type'] == 'out', 'Amount'].sum()
        bal = income - expenses
        return round(bal, 2)


app = QApplication([]) 

#Show the window
app_logic = Ui()
app_logic.window.show()
app.exec()

## DEBUGGING STUFF ##
#sorted_df = tracker.get_sorted_transactions(by="Date", ascending=False)
#print(sorted_df.head())
#tracker.delete_all_transactions(data)
