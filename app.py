# %%
#libraries
# Importing the libraries
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from apyori import apriori
import tkinter
# %%
#processing the data
data= pd.read_csv('TV Shows - Association Rule Learning.csv',header=None)
transactions = []
for i in range(0,9690):#row size    
     transactions.append([str(data.values[i,j]) if str(data.values[i,j]) != 'nan' else None for j in range(0,32)])# column size


# %%
#training apriori on the dataset
transactions = [list(filter(None, transaction)) for transaction in transactions]#removing nan values

#training apriori on the dataset
rules = apriori(transactions = transactions, min_support = 0.003, min_confidence = 0.25, min_lift = 3.7, min_length = 2, max_length = 3)
result=list(rules)
# Visualising the results
result

# %%
#organizing the output into pandas dataframe
def inspect(results):
    lhs         = [tuple(result[2][0][0])[0] for result in results]
    rhs         = [tuple(result[2][0][1])[0] for result in results]
    supports    = [result[1] for result in results]
    confidences = [result[2][0][2] for result in results]
    lifts       = [result[2][0][3] for result in results]
    return list(zip(lhs, rhs, supports, confidences, lifts))
resultsinDataFrame = pd.DataFrame(inspect(result), columns = ['Left Hand Side', 'Right Hand Side', 'Support', 'Confidence', 'Lift'])
resultsinDataFrame.head(20)

# %%
resultsinDataFrame.nlargest(n = 10, columns = 'Lift')

# %% [markdown]
# perfect!
root = tkinter.Tk()
root.title("Show Recommender")
root.configure(bg="Black")
root.geometry(f'{int(root.winfo_screenwidth()//1.8)}x{root.winfo_screenheight()}')
label = tkinter.Label(root, text="Welcome to the Show Recommender!", bg="Black", fg="Goldenrod", font=("Helvetica", 16))
label.pack(side=tkinter.TOP, pady=10)
# Frame for buttons
button_frame = tkinter.Frame(root, bg="Black")
button_frame.pack(side=tkinter.TOP, fill=tkinter.BOTH, expand=True)

#
recommendation_frame = tkinter.Frame(root, bg="Black")
recommendation_frame.pack(side=tkinter.BOTTOM, fill=tkinter.BOTH, expand=True)

def if_you_watched():
    label = tkinter.Label(button_frame, text="If you watched", bg="Black", fg="Blue", font=("Helvetica", 16))
    label.grid(row=0, column=0, columnspan=5, pady=10)
    for i in range(0, len(resultsinDataFrame)):
        button = tkinter.Button(button_frame, text=resultsinDataFrame.iloc[i, 0], 
                                command=lambda i=i: show_recommendation(i), 
                                bg="Black", fg="Red", font=("Helvetica", 12))
        button.grid(row=(i // 5) + 1, column=i % 5, padx=5, pady=5)

def show_recommendation(show):
    # Clear previous recommendations
    if len(recommendation_frame.winfo_children()) > 3:
        for widget in recommendation_frame.winfo_children():
            widget.destroy()    
    label = tkinter.Label(recommendation_frame, 
                          text="If you watched " + resultsinDataFrame.iloc[show, 0] + 
                               " you may also like " + resultsinDataFrame.iloc[show, 1], 
                          bg="Black", fg="green", font=("Helvetica", 12))
    label.pack(pady=10)



if_you_watched()
root.mainloop()


