# Loading products
def load_products(filename="products.txt"):
    products = []
#Exception Handeling 
    try:
        with open(filename, 'r') as file:
            for line in file:
                name, brand, quantity, cost, country = line.strip().split(',')
#Append input
                products.append({  
                    'name': name,
                    'brand': brand,
                    'quantity': int(quantity),
                    'cost_price': float(cost),
                    'country': country
                })
# Handeling when file is not found
    except FileNotFoundError:
        print(f"Error: File '{filename}' not found.")
# Handeling when datatype is wrong for user input
    except ValueError:
        print("Error: Invalid data format in file.")
# Handeling any other exceptions
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    
    return products
