import json #for managing files https://docs.python.org/3/library/json.html
from tkinter import *  #for creating a gui https://docs.python.org/3/library/tkinter.html
import pandas as pd #for data manipulation and managing big data https://pandas.pydata.org/
import matplotlib #for creating graphs https://matplotlib.org/
from matplotlib.figure import Figure #for creating graphs https://matplotlib.org/
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg #for creating graphs https://matplotlib.org/
import os

from PySide6.QtWidgets import QApplication
from PySide6.QtUiTools import QUiLoader
from PySide6.QtCore import QFile

##SETUP FOR DESIGNER APP FORM##
app = QApplication([])

loader = QUiLoader()
ui_file = QFile("Front_ui.ui")
ui_file.open(QFile.ReadOnly)
window = loader.load(ui_file)
ui_file.close()
##SETUP FOR DESIGNER APP FORM##

## methods calling logic ##
def tester():
    print("Hello, world!")

## methods calling logic ##

## connecting buttons to logic ##
window.btn_load.clicked.connect(tester)

##connecting buttons to logic ##

#Show the window
window.show()
app.exec()

class TransactionLog:
    def __init__(self, csv=None):
        self.df = pd.DataFrame(columns=["Type", "Name", "Amount"])
        if csv:
            self.read_file(csv)

    def read_file(self, filename): #reads new file containing transaction details 
        self.df = pd.read_csv(filename)
        
    def delete_all_transactions(self, filename): #wipes transaction records
        #currently deletes entire file (in future change to certain logs etc)
        if os.path.exists(filename):
            os.remove(filename)
            print("File Deleted!")
        else: print("File Not Found!")

    def get_sorted_transactions(self, by="Type", ascending=True): #sorts by whatever column name given
        return self.df.sort_values(by=by, ascending=ascending)

#data = input("Enter filepath: ")
#tracker = TransactionLog(data)
#print(tracker.df.head())

## DEBUGGING STUFF ##
#sorted_df = tracker.get_sorted_transactions(by="Date", ascending=False)
#print(sorted_df.head())
#tracker.delete_all_transactions(data)
