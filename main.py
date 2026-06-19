# main python file

from read import load_products
from write import save_products
from operations import display_products, restock_products, sell_products

def main():
    products = load_products()   #loading products

    while True:                     # conditional print
        print("\n_weCare_")
        print("1. Display Products")
        print("2. Sell Products")
        print("3. Restock Products")
        print("4. Exit")
        choice = input("Enter choice: ")

        if choice == '1':             # if-else for different functions according to user input
            display_products(products)
        elif choice == '2':
            sell_products(products)
            save_products(products)
        elif choice == '3':
            restock_products(products)
            save_products(products)
        elif choice == '4':
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":  # Calling main function if program is run directly
    main()
