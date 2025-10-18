""" Pandas DataSeries:  
a. Write a Pandas program to create and display a one-dimensional array-like 
object containing an array of data using Pandas module.  
b. Write a Pandas program to convert a Panda module Series to Python list and 
it's type. """


# sub program a)
import pandas as pd 
data = [10, 20, 30, 40, 50] 
Series = pd.Series(data) 
print("one dimensional array-like object(Pandas Series):") 
print(Series)

#  sub program b)
import pandas as pd 
data = pd.Series([10, 20, 30, 40, 50]) 
print("Pandas Series:") 
print(data) 
py_list=data.tolist() 
print(py_list) 
print("\nType of the converted object:", type(py_list))
