# write.py
#saving in txt file
def save_products(products, filename="products.txt"):
    # opening file
    with open(filename, 'w') as file:
        # looping products
        for p in products:
            line = f"{p['name']},{p['brand']},{p['quantity']},{p['cost_price']},{p['country']}\n"
            file.write(line)
