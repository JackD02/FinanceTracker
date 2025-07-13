import json #for managing files https://docs.python.org/3/library/json.html
from tkinter import *  #for creating a gui https://docs.python.org/3/library/tkinter.html
import pandas as pd #for data manipulation and managing big data https://pandas.pydata.org/
import matplotlib #for creating graphs https://matplotlib.org/
from matplotlib.figure import Figure #for creating graphs https://matplotlib.org/
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg #for creating graphs https://matplotlib.org/
import os

class TransactionLog:
    def __init__(self, csv=None):
        self.df = pd.DataFrame(columns=["Type", "Name", "Amount"])
        if csv:
            self.read_file(csv)

    def read_file(self, filename): #reads new file containing transaction details 
        self.df = pd.read_csv(filename)
        
    def delete_all_transactions(self, filename): #wipes transaction records
        if os.path.exists(filename):
            os.remove(filename)
            print("File Deleted!")
        else: print("File Not Found!")

    def get_sorted_transactions(self, by="Type", ascending=True):
        return self.df.sort_values(by=by, ascending=ascending)

data = input("Enter filepath: ")
tracker = TransactionLog(data)
print(tracker.df.head())

## DEBUGGING STUFF ##
#sorted_df = tracker.get_sorted_transactions(by="Amount", ascending=True)
#print(sorted_df.head())
#tracker.delete_all_transactions(data)
