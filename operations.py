# operations.py

#Generating timestamp by importing datetime function
import datetime

#Display all available products according to txt file prepared
def display_products(products):
    print("Available Products:")
    print("Name".ljust(15) + "Brand".ljust(15) + "Price(Rs.)".rjust(12) + "   " + "Stock".rjust(5) + "   " + "Country")
    print("-" * 65)
    for p in products:
# Doubling selling price
        selling_price = p['cost_price'] * 2
        print(p['name'].ljust(15) +
              p['brand'].ljust(15) +
              str(round(selling_price, 2)).rjust(12) + "   " +
              str(p['quantity']).rjust(5) + "   " +
              p['country'])

# Creating a function for resticking details and generating invoice accordingly
def restock_products(products):
    vendor_name = input("Enter supplier name: ")
    total_cost = 0
    now = datetime.datetime.now()
# Unique filename generation using user info and timestamp for a unique id.
# Using date and time for unique id ensures no id is duplicated. 
    filename = "invoice_restock_" + vendor_name + "_" + now.strftime('%Y%m%d_%H%M%S') + ".txt"

    with open(filename, 'w') as f:
        f.write("Vendor: " + vendor_name + "\nDate: " + str(now) + "\n\n")
        f.write("Restocked Items:\n")
# while tuue helps taking multiple data until the user is done
        while True:
            product_name = input("Enter product to restock (or 'done'): ")
            if product_name.lower() == 'done':
                break
            brand = input("Enter brand: ")
            quantity = int(input("Enter quantity to add: "))
            new_cost = float(input("Enter new cost price: "))
            country = input("Enter country of origin: ")

            for p in products:
                if p['name'].lower() == product_name.lower() and p['brand'].lower() == brand.lower():
                    p['quantity'] += quantity
                    p['cost_price'] = new_cost
                    break
            else:
                products.append({
                    'name': product_name,
                    'brand': brand,
                    'quantity': quantity,
                    'cost_price': new_cost,
                    'country': country
                })

            total = quantity * new_cost
            total_cost += total
            f.write(product_name + " (" + brand + ") - Quantity: " + str(quantity) + ", Unit Cost: " + str(new_cost) + ", Total: " + str(total) + "\n")

        f.write("\nTotal Restock Cost: Rs. " + str(total_cost) + "\n")
        print("Restock invoice generated: " + filename)

def sell_products(products):
    customer_name = input("Enter customer name: ")
    selected_items = []
    total_amount = 0

    while True:
        product_name = input("Enter product name to buy (or 'done' to finish): ")
        if product_name.lower() == 'done':
            break
        quantity = int(input("Enter quantity to buy: "))

#Checking if the product pre-exists and update it if yes
        for p in products:
            if p['name'].lower() == product_name.lower():
                free_items = quantity // 3
                total_quantity = quantity + free_items
                if total_quantity > p['quantity']:
                    print("Not enough stock!")
                    break
#if it doesnt, ass as a new input                
                selling_price = p['cost_price'] * 2
                total_price = selling_price * quantity
                total_amount += total_price

                p['quantity'] -= total_quantity

                selected_items.append({
                    'name': p['name'],
                    'brand': p['brand'],
                    'quantity': quantity,
                    'free': free_items,
                    'unit_price': selling_price,
                    'total': total_price
                })
                break
        else:
            print("Product not found.")

    if selected_items:
        now = datetime.datetime.now()
        filename = "invoice_sale_" + customer_name + "_" + now.strftime('%Y%m%d_%H%M%S') + ".txt"
        with open(filename, 'w') as f:
            f.write("Customer: " + customer_name + "\nDate: " + str(now) + "\n\n")
            f.write("Items:\n")
            for item in selected_items:
                f.write(item['name'] + " (" + item['brand'] + ") - Bought: " + str(item['quantity']) + ", Free: " + str(item['free']) + ", Unit Price: " + str(item['unit_price']) + " | Subtotal: Rs. " + str(item['total']) + "\n")
            f.write("\nTotal Amount: Rs. " + str(total_amount) + "\n")
        print("Invoice generated: " + filename)
