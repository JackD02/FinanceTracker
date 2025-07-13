import json #for managing files https://docs.python.org/3/library/json.html
from tkinter import *  #for creating a gui https://docs.python.org/3/library/tkinter.html
import pandas as pd #for data manipulation and managing big data https://pandas.pydata.org/
import matplotlib #for creating graphs https://matplotlib.org/
from matplotlib.figure import Figure #for creating graphs https://matplotlib.org/
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg #for creating graphs https://matplotlib.org/
import graphviz

def begin():
    data = input("Enter filepath: ")
    print(f"Filepath: {data}")
    read_file(data)

def read_file(filepath): #reads new file containing transaction details 
    df = pd.read_csv(filepath)
    print(df.head())
    return
    
def delete_transactions(): 
    return

def sort_by_date():
    return

def sort_by_name():
    return

begin()