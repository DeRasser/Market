class Market:
    
    products = {}
    def __init__(self, name, price):
        self.name = name
        self.price = price
        self.products[self.name] = self.price
    
    @classmethod
    def show_products(cls):
        if cls.products:
            res = []
            for key, value in cls.products.items():
                res.append(f'{key}: {value}')
            return '\n'.join(res)
        else:
            return 'There is no any product:('
    
    @classmethod
    def find_product(cls, product):
        if product in cls.products:
            return f'{product}: {cls.products[product]}'
        else:
            return 'Sorry, there is no such product here:('
        

once = True
while True:
    if once:
        menu = int(input('Hello. Welcome to our Market. What would you like to do?\n1 - To add a product\n2 - To show all products\n3 - To find a product\n4 - Exit\n'))
        once = False
    else:
        menu = int(input('Any other option?\n'))
    
    if menu == 1:
        name = input('Enter the name of the product: ')
        price = int(input('Enter the price of your product: '))
        product = Market(name, price)
        print('Your product added successfully!')
    elif menu == 2:
        print(Market.show_products())
    elif menu == 3:
        product = input('Enter the product name you want to find: ')
        product = product.capitalize()
        print(Market.find_product(product))
    elif menu == 4:
        exit()
        