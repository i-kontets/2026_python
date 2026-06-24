def print_price(price,func):
    print('価格は'+func(price)+'です')

def price_without_tax(price):
    return f'税抜き{price}円'

def price_with_tax(price):
    return f'税込み{int(price*1.1)}円'

price = 800
print_price(price,price_without_tax)
print_price(price,lambda price:f'税抜き{price}円')
print_price(price,lambda price:f'税込み{int(price*1.1)}円')