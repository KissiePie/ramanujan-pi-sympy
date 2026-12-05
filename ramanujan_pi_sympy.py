import sympy
from sympy import *
k = symbols("k") #the variable in the equation well use will be known as "k"
n = 7 #number of timees for i 
k0 = 0 #subbing the first value of the series
x = 2*sqrt(2)/9801 #the first part of the series outside the sum
function_pi = (factorial(4*k) * (1103 + 26390*k))/((factorial(k))**4 *396**(4*k)) #the ramanjunn function without the sum and bounds
result_pi = function_pi.subs(k,k0) #the first term of the series
for i in range (1,n):
    pi_equation = Sum(function_pi,(k,0,oo)) #the equation written down
    result_pi += function_pi.subs(k,i) #subbing the rest of the terms into the equation to approximate the value of pie
inverse_pi_1 = 1/x * pi_equation #this is for the written equation not the value approximation
pi_equation_2 = x * result_pi #this is to find the approximated value of pie
pi_value = 1/pi_equation_2 
print("Ramanjunn Equation: ") , pretty_print(inverse_pi_1) #ramanjunn equation written using sympy
print()
print()
print("Answer:") , pretty_print(pi_value) #the value of pie using sympy
print()
print()
print("Decimal approximation:") , print(pi_value.evalf(1000)) #the decimal qpproximation of pie
