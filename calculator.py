class Calculator:
    def add(self,a,b):
        return a+b
    def product(self,a,b):
        return a*b
        
from calculator import Calculator
import math
obj=Calculator()
print(obj.add(5,6))
print(obj.product(5,8))
