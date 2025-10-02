class OnlineShop:
    def __init__(self, commodity, number, price):
        self.commodity = commodity
        self.number = number
        self.price = price

        


n = int(input('enter your order quantity: '))

orders = []
total_price = 0

while n > 0:
    commodity = input('enter your commodity: ')
    number = int(input('enter the number of your commodity: '))
    price = int(input('enter the price of your order: '))

    order = OnlineShop(commodity, number, price)  
    orders.append(order)

    total_price += number * price

    n -= 1


for o in orders:
    print([f'commodity: {o.commodity}', 
           f'number: {o.number}', 
           f'price: {o.price}', ])

print("Total Price of All Orders:", total_price)