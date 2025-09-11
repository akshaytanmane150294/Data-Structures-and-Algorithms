from Product import Product
from ShoppingCart import ShoppingCart
from MyStore import MyStore
from Product import Product
from ShoppingCart import ShoppingItem
import pickle
def main():
    # File name for pickling
    pickle_file = 'user_session.pkl'

    # Check if pickle file exists
    try:
        with open(pickle_file, 'rb') as f:
            store, scart = pickle.load(f)
    except FileNotFoundError:
        # Initialize store and scart if pickle file doesn't exist
        # fname = 'ProductsData.txt'
        fname = 'B:\\DataStructure\\PythonAssign\\Assignment4\\ProductsData.txt'
        store = MyStore()
        plist = store.read_products_from_file(fname)
        scart = ShoppingCart() # empty shopping cart
    main_menu = '1: View Products' + '\n' + '2: Shop' + '\n' + \
                '3: Checkout' + '\n' + '4: Add Another Product' + '\n5: Remove Product' + '\n0: Exit'
    shopping_menu = '\t1: Add Product to Cart' + '\n\t' + '2: Remove Product From Cart' + '\n\t' + '3: Show Cart' + '\n\t' + '4: Clear Cart' + '\n\t' + '0: back to main'
    menu_option = 1
    while menu_option > 0:
        print('\n'+main_menu)
        menu_option = input('Please enter an option: ')
        menu_option = int(menu_option)
        if menu_option == 0:
            print('Session saved...')
            print('Thank you...')
            break # exit main loop
        if menu_option == 1:
            store.show_products()
        if menu_option == 2:
            shopping_menu_option = 1
            while shopping_menu_option > 0:
                print('\n'+shopping_menu)
                soption = input('\tPlease enter a shopping option: ')
                shopping_menu_option = int(soption)
                if shopping_menu_option == 1: # Add to cart
                    pid_qty = input('\tPlease enter productid,qty to buy (ex: 1001,3): ')
                    if (pid_qty.index(',')< 0):
                        print('Invalid productid,qty specified..')
                    else:
                        parts = pid_qty.split(',')
                        pid = int(parts[0])
                        qty = int(parts[1])
                        pr = store.get_product(pid)
                        if pr != None:
                            scart.add_item(pr, qty)
                            print('Product added to cart.')
                if shopping_menu_option == 2: # Remove from cart
                    pid = input('\tPlease enter productid to remove from cart: ')
                    scart.remove_item(int(pid))
                    print('Product removed from cart.')
                if shopping_menu_option == 3: # View cart
                    scart.show_cart()
                if shopping_menu_option == 4: # Clear cart
                    scart = ShoppingCart()
                    print('Cart cleared.')
        if menu_option == 3: # checkout
            total = scart.compute_total()
            print(total)
            total_after_discount = scart.apply_discount(total)
            print('\n------check out info---------')
            print('Total Amount = ', total, ' Total Amount after discount=', total_after_discount)
        if menu_option == 4: #Add another product
            print("Enter New Product- Format must be- ProductId,ProductName,Price,Category:")
            inp = str(input())
            st = inp + "\n"
            parts = st.split(',')
            pr = Product(int(parts[0]), parts[1], float(parts[2]), parts[3])
            sl = store.add(pr)
            print('Product added.')
        if menu_option == 5: #Remove another product
            pid = int(input('Please enter productid to remove: '))
            store.plist = [p for p in store.plist if p.product_id != pid]
            print('Product removed.')

    # Save state to pickle file
    with open(pickle_file, 'wb') as f:
        pickle.dump((store, scart), f)

if __name__ == "__main__":
    main()
