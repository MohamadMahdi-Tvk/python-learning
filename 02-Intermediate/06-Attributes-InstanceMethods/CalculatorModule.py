class Calculator:
    def sum(self, a, b):
        print(f"{a} + {b} = {a + b}")
    
    def subtract(self, a, b):
        print(f"{a} - {b} = {a - b}")
    
    def multiply(self, a, b):
        print(f"{a} * {b} = {a * b}")
    
    def division(self, a, b):
        print(f"{a} / {b} = {a / b}")
    

myCalc = Calculator()
    
myCalc.sum(3, 6)
myCalc.subtract(6, 3)
myCalc.multiply(3, 6)
myCalc.division(6, 3)