#---------------------------------------------------------------------------
# PHY1038 Assignment 1 - Newton-Raphson root finder
#---------------------------------------------------------------------------

#inputs
from scipy import optimize

#functions
def run(x):
        y = a * (x) ** 3 + b * (x) ** 2 + c * (x) + d
        y1 = 3 * a * (x) ** 2 + 2 * b * (x) + c
        x = x - y / y1
        return x

def y_0(x0,a,b,c,d):
    i = a*(x0)**3 + b*(x0)**2 + c*(x0) + d
    return i
    
def y_1(x0,a,b,c,d):
    i = 3*a*(x0)**2 + 2*b*(x0) + c
    return i 
    
    
#inputs
print("please input the values of a,b,c and d that correspond to ax^3 + bx^2 + cx + d")
a = float(input("Input a: "))
b = float(input("Input b: "))
c = float(input("Input c: "))
d = float(input("Input d: "))
x0 = float(input("Please input the starting value for x: "))

#pre loop preparations
x01 = x0
x1 = run(x0)
runs = 0

#while loop that does the iterations
while round(x1 , 6) != round(x0 , 6):
    x0 = x1
    x1 = run(x1)
    runs = runs + 1

#optimize.newton method
x2 = optimize.newton(y_0 , x0 , fprime = y_1 , args = (a , b , c , d) , tol = 1e-6)

#test outputs
#print(round(x1 , 6))
#print(runs)
#print(round(x2 , 6))

#final output
print('''
The program conducts the Newton-Raphson method, here are the results.
The initial guess was: %g.
The value of the root for my method was: %g.
The value of the root for the optimize.newton method was: %g.
The tolerence used was: 10^-6.
The number of iterations was: %g.''' %(round(x01 , 6) , round(x1 , 6) , round(x2 , 6) , runs))

