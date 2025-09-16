import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import pycountry
from thefuzz import process


#load data
freedom = pd.read_csv("/Users/georgealvarez/Desktop/FITW.csv")
HRI = pd.read_csv("/Users/georgealvarez/Desktop/HRI.csv")

print(freedom.head(5))
print(HRI.head(5))

