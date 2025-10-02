class Calculator:
    def __init__(self, n1, n2):
            self.n1 = n1
            self.n2 = n2
    def add(self):
          su = self.n1 + self.n2

          return su
    def multiply(self):
          mul = self.n1 * self.n2
          
          return mul
    def subtraction(self):
          subtract = self.n1 - self.n2

          return subtract
    def devide(self):
          dev = self.n1 / self.n2

          return dev
    def power(self):
          get_power = self.n1 ** self.n2

          return get_power
    def percentage(self):
          per = (self.n1 * self.n2) / 100

          return per
    def operate_selection(self, op):
          if op == 'add':
                return self.add()
          elif op == 'multiply':
                return self.multiply()
          elif op == 'subtraction':
               return self.subtraction()
          elif op == 'devide':
                return self.devide()
          elif op == 'power':
                return self.power()
          elif op == 'percentage':
                return self.percentage()


op = input('Select the operate you want:(add/multiply/subtraction/devide/power/percentage)')



n1 = float(input('Enter a number:'))
n2 = float(input('Enter a number:'))

obj = Calculator(n1, n2)

print(obj.operate_selection(op))