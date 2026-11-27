def quote(price, quantity, shipping=3000):
    subtotal = price * quantity
    return subtotal + shipping

total = quote(8000, 3)
print(total)

total = quote(8000, 3, shipping=0)
print(total)