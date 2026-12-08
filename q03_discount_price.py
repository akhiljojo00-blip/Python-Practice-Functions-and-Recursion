def discount_price(price, discount=10):
    final_price = price - (price * discount / 100)
    return final_price


print(discount_price(1000))
print(discount_price(1000, 25))
print(discount_price(discount=50, price=800))