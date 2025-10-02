import random
class Bank:
    def __init__(self, balance=2000000, user_card_number='0'):
        self.balance = balance
        self.user_card_number = user_card_number

    def get_card_number(self):
        a = input('enter card number:')
        return a
    def Fund_transfer(self):
        t = int(input('enter the amount to be transferred:'))
        if (self.balance - 20000) >= t :
            self.balance -= t 
            print('the amount has been transferred')
            # print(self.balance)
            k_r_list = []
            lst = [1, 2, 3, 4, 5, 6, 7, 8 ,9, 10]
            k_r = random.sample(lst, 5)
            print(f'Your tracking code is equal to :{k_r}')
            k_r_list.append(k_r)
        else:
            print('insufficient balance')
            self.Fund_transfer()

    def card_to_card(self):
        card_number = self.get_card_number()
        if len(card_number) == 16:
            print('succed')
            self.Fund_transfer()

        else:
            print('no succed')
            self.card_to_card()

obj = Bank(user_card_number='6037998544357646')
obj.card_to_card()