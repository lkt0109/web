def basket_total(*args):
    return sum(args)

def dic_product(**kwargs):
    return kwargs

items = [("coffee", 2000), ("breadbread", 3000), ("candycandycandy", 1000), ("wafflewaffle", 4000), ("latte", 2500)]

print(basket_total(items[0][1], items[1][1], items[2][1], items[3][1], items[4][1]))
print(dic_product(name=items[0][0], price=items[0][1]))

print(sorted(items, key=lambda item: len(item[0])))