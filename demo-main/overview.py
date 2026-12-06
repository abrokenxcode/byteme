import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import csv
with open("data/titanic.csv", newline = '') as f:
    reader = csv.reader()
    header = next(reader)
    count = 0
    for data in reader:
        print(data)
        c+=1
        
        
  

