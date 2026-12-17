import numpy as np
#numpy: python library for numerical calculations
import matplotlib.pyplot as plt
# matplotlib: library used to draw graphs, pyplot: provides functions for plotting


#### function and derivative
# #define the function
# def f(x):
#     return x**2

# #derivative
# def df(x):
#     return 2*x

# x = np.linspace(-5,5,50)
# #linspace: generates equally spaced numbers between starting and ending point
# #linspace(starting value, ending value, number of values to generate)

# plt.plot(x,f(x), label="f(x)=x^2")
# #plt.plot()-> draws a graph; x-> values along horizontal axis, f(x)-> corresponding function values along vertical axis 
# # label-> gives a name for the ledger
# plt.plot(x,df(x), label="f'(x)=2x")
# plt.axhline(0)
# #this draws a horizontal line and it specifies the y coordinate, i.e.: it draws a horizontal line at y=0, this is the x-axis
# plt.axvline(0)
# #this daws the vertical line and it specifies the x coordinate, i.e.: it draws a vertical line at x=0, which is the y-axis

# plt.xlabel("x") #name for the horizontal axis
# plt.ylabel("f(x)") #name for the vertical axis
# plt.title("Understanding the function and its derivative") #gives the title on the top 
# plt.legend() #this displays the label specified earlier as legend
# plt.grid() #adds grid lines to the graph

# plt.show() #this displays the completed graph on the screen

# #derivative at different points
# points = [-3,-1,0,1,3]
# for x in points:
#     print(f"x={x}, derivative = {df(x)}")

####gradient descent
def f(x):
    return x**2
#here this funtion is defined as loss function; a loss function measures how far a model's prediction is from the desired result.
# and the goal is find the value of x that produces the smallest loss

def gradient(x):
    return 2*x
# gradient is the derivative of the loss function and it tells the slope of the function at the current postition
# gradient tells which diretion the function is increasing, to minimize the function, we have to move in the opposite direction
x=4.0 #starting position of the curve
learning_rate=0.9 #learnign rate controls how big each step willbe

for i in range(20):
    x = x-learning_rate*gradient(x)
    #this line is the actual gradient descent update
    print(
        #f".." -> f-string which allows to insert python variables directly into text
        f"Iteration:{i+1},"
        f"x:{x:.5f}," #displays x with exactly 5 decimal points
        f"Loss:{f(x):.5f}"
    )
    