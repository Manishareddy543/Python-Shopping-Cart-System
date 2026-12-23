'''shopping cart
admin role


user role'''
import os
import datetime
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
def get_file_path(filename):
    return os.path.join(BASE_DIR, filename)
print('='*70)
print(' '*20,"shopping cart system",' '*30)
print('='*70)

categories=['Electronics','Mobiles','Clothing']
items=[['laptop','mouse','keyboard'],['phone','charger','earphones'],['shirt','jeans','shoes']]
prices=[[50000,500,1000],[20000,800,1500],[1200,1800,2500]]
quantities=[[10,20,15],[8,25,20],[30,15,10]]
cart_users=[]
cart_items=[]
cart_prices=[]
cart_quantities=[]
cart_categories=[]
user_list=[]
def save_orders(cart_index):
    file_path = get_file_path("orders.txt")

    with open(file_path, "a") as file:
        file.write(f"Order Date: {datetime.datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n")
        for i in range(len(cart_items[cart_index])):
            file.write(
                f"{current_user},{cart_items[cart_index][i]},"
                f"{cart_prices[cart_index][i]},"
                f"{cart_quantities[cart_index][i]}\n"
            )

        file.write("-----\n")

    print("Order saved successfully!")
    print("File location:", file_path)

try:
    with open(get_file_path("users.txt"),"r") as file:
        for line in file:
            data=line.strip().split(",")
            user_list.append([int(data[0]),data[1],data[2]])
except FileNotFoundError:
    pass


def view_my_orders():
    file_path = get_file_path("orders.txt")

    print("=" * 60)
    print("MY ORDER HISTORY")
    print("=" * 60)

    try:
        with open(file_path, "r") as file:
            orders = file.readlines()

        order_number = 1
        total_amount = 0
        order_found = False
        user_order_found = False
        order_date = ""

        for line in orders:
            data = line.strip()

            if data == "-----":
                if order_found:
                    print("Total Amount:", total_amount)
                    print("-" * 60)
                    order_number += 1
                    total_amount = 0
                    order_found = False

            elif data.startswith("Order Date:"):
                order_date = data

            elif data:
                details = data.split(",")

                customer_name = details[0]
                product = details[1]
                price = int(details[2])
                quantity = int(details[3])

                if customer_name == current_user or customer_name == str(current_user_id):
                    if not order_found:
                        print("\nOrder Number:", order_number)
                        print(order_date)
                        order_found = True
                        user_order_found = True

                    print("Customer Name:", customer_name)
                    print("Product Name:", product)
                    print("Price:", price)
                    print("Quantity:", quantity)

                    total_amount += price * quantity

        if order_found:
            print("Total Amount:", total_amount)
            print("-" * 60)

        if not user_order_found:
            print("No orders found for this user")

    except FileNotFoundError:
        print("No orders found for this user")




order_list=[]
current_user=""
current_user_id=""



def save_products():
    file_path = get_file_path("products.txt")

    with open(file_path, "w") as file:
        for i in range(len(categories)):
            for j in range(len(items[i])):
                file.write(
                    f"{categories[i]},{items[i][j]},"
                    f"{prices[i][j]},{quantities[i][j]}\n"
                )
def save_cart():
    file_path = get_file_path("carts.txt")

    with open(file_path, "w") as file:
        for i in range(len(cart_users)):
            for j in range(len(cart_items[i])):
                file.write(
                    f"{cart_users[i]},"
                    f"{cart_items[i][j]},"
                    f"{cart_prices[i][j]},"
                    f"{cart_quantities[i][j]},"
                    f"{cart_categories[i][j]}\n"
                )

    print("Cart saved successfully!")


def load_cart():
    file_path = get_file_path("carts.txt")

    try:
        with open(file_path, "r") as file:
            for line in file:
                data = line.strip().split(",")

                if len(data) != 5:
                    continue

                user = data[0]
                item = data[1]
                price = int(data[2])
                quantity = int(data[3])
                category = int(data[4])

                if user not in cart_users:
                    cart_users.append(user)
                    cart_items.append([])
                    cart_prices.append([])
                    cart_quantities.append([])
                    cart_categories.append([])

                index = cart_users.index(user)

                cart_items[index].append(item)
                cart_prices[index].append(price)
                cart_quantities[index].append(quantity)
                cart_categories[index].append(category)

    except FileNotFoundError:
        pass
def load_products():
    try:
        with open(get_file_path("products.txt"), "r") as file:

            for i in range(len(categories)):
                items[i].clear()
                prices[i].clear()
                quantities[i].clear()

            for line in file:
                data = line.strip().split(",")

                category = data[0]
                product = data[1]
                price = int(data[2])
                quantity = int(data[3])

                index = categories.index(category)

                items[index].append(product)
                prices[index].append(price)
                quantities[index].append(quantity)

    except FileNotFoundError:
        save_products()


load_products()
load_cart()
running=True
while running:
    print("1.Owner Section\n2.User Section\n3.Exit")
    choose=int(input("choose one option: "))
    print('-'*70)

    
    if choose==1:
        print(' '*20,"Welcome to Owner section")
        print('-'*70)

        
        owner_running=True
        while owner_running:
            
            
            print("1. Add Products\n2. Update Products\n3. Remove Products\n4. View Products\n5. View Users\n6. View Order History\n7. Exit")
            select=int(input("Select one option: "))

                
            if select==1:
                print("Available Categories")
                for i in range(len(categories)):
                    print(i+1,".",categories[i])
                chse=int(input("Enter category number: "))
                if chse>=1 and chse<=len(categories):
                    index=chse-1
                    product_name=input("Enter Product Name: ")
                    price=int(input("Enter Price: "))
                    quantity=int(input("Enter Quantity: "))
                    if price <= 0 or quantity < 0:
                        print("Invalid price or quantity")
                    elif product_name in items[index]:
                        print("products already exists")
                    else:
                        items[index].append(product_name)
                        prices[index].append(price)
                        quantities[index].append(quantity)
                        save_products()

                        print("Products added Successfully")
                else:
                    print("Invalid category number")
                
                
            elif select == 2:
                if not categories:
                    print('No categories Available')
                elif not any(items):
                    print('No items available')
                else:
                    print('=' * 70)
                    print(f"{'Available Categories':^70}")
                    print('=' * 70)
                    for i in range(len(categories)):
                        print(i + 1, ".", categories[i])
                    slkt = int(input('Enter category number to update: '))-1
                    if 0 <= slkt < len(categories):
                        print(' '*30)
                        print('Available Category items')
                        print(' '*30)
                        i=0
                        while i<len(items[slkt]):
                            print(f'{i+1}',items[slkt][i])
                            i+=1
                        rem = input('Select item name to update: ').lower()
                        for i in range(len(items[slkt])):
                            if items[slkt][i] == rem:
                                new_item = input('Enter new item name: ').lower()
                                if new_item in items[slkt] and new_item != items[slkt][i]:
                                    print("Product already exists")
                                else:
                                    new_price = int(input('Enter new price: '))
                                    new_quantity = int(input('Enter new quantity: '))
                                    if new_price<=0 or new_quantity<0:
                                        print("Invalid price or quantity")
                                    else:
                                        items[slkt][i] = new_item
                                        prices[slkt][i] = new_price
                                        quantities[slkt][i] = new_quantity

                                        save_products()

                                        print('Item updated successfully')
                                break
                        else:
                            print('Item not found')
                    else:
                        print('Invalid category number')        
                    
                
            elif select==3:
                print("Available categories")
                for i in range(len(categories)):
                    print(i+1,".",categories[i])
                chice=int(input("Enter category number: "))
                if chice>=1 and chice<=len(categories):
                    index=chice-1
                    product=input("Enter product name to remove: ")
                    if product in items[index]:
                        product_index=items[index].index(product)
                        items[index].pop(product_index)
                        prices[index].pop(product_index)
                        quantities[index].pop(product_index)

                        save_products()

                        print("Product Removed Successfully")
                        
                    else:
                        print("Product not Found")
                else:
                    print("Invalid category number")
                        
                    
            elif select==4:
                print("Available Products")
                for i in range(len(categories)):
                    print(i+1, ".",categories[i])
                choice=int(input("Enter category number: "))
                if choice>=1 and choice<=len(categories):
                    index=choice-1
                    print("=" * 50)
                    print(' '*20,categories[index],' '*30)
                    print("=" * 50)
                    print(f"{'ID':<5}{'Product Name':<25}{'Price':<10}{'Quantity':<10}")
                    print("-" * 50)
                    for i, (item, price, quantity) in enumerate(zip(items[index],prices[index],quantities[index]),1):
                        print(f"{i:<5}{item:<25}{price:<10}{quantity:<10}")

                else:
                    print("Invalid category number")
                
                    
        
            elif select==5:
                if not user_list:
                    print("NO users registered")
                else:
                    print('\nRegistered users are: ')
                    print('-'*70)
                    print('ID',' '*7,'NAME',' '*7,'PHONE')
                    print('-'*70)
                    for user in user_list:
                        print(user[0], ' '*7,user[1], ' '*7,user[2])
                    
               
            elif select==6:
                view_orders()

            elif select==7:
                print("Exiting from ADMIN section")
                owner_running=False
            else:
                print("Invalid section")


                
    elif choose==2:
        
        
        print(' '*20,"Welcome to User section")
        print('-'*70)

        
        user_running=True
        while user_running:
            
            print("1. Register\n2. View Products\n3. Add to Cart\n4. Remove from Cart\n5. View Cart\n6. Checkout\n7. View My Orders\n8. Exit")
            slkt=int(input("Select one option: "))
            cart_index = -1

            if current_user in cart_users:
                cart_index = cart_users.index(current_user)
            if slkt == 1:
                user_id = int(input("Enter user id: "))
                name = input("Enter user name: ")
                contact_number = input("Enter phone number: ")

                existing_user = None

                for user in user_list:
                    if user[0] == user_id or user[2] == contact_number:
                        existing_user = user
                        break

                if existing_user:
                    if existing_user[0] == user_id and existing_user[2] == contact_number:
                        current_user_id = existing_user[0]
                        current_user = existing_user[1]
                        
                        print("Already registered")
                        print("Welcome", current_user)
                        if current_user not in cart_users:
                            cart_users.append(current_user)
                            cart_items.append([])
                            cart_prices.append([])
                            cart_quantities.append([])
                            cart_categories.append([])
                    else:
                        print("User ID or phone number is already registered with different details")

                else:
                    user_list.append([user_id, name, contact_number])
                    current_user = name
                    current_user_id = user_id
                    cart_users.append(current_user)
                    cart_items.append([])
                    cart_prices.append([])
                    cart_quantities.append([])
                    cart_categories.append([])
                    with open(get_file_path("users.txt"), "a") as file:
                        file.write(f"{user_id},{name},{contact_number}\n")

                    print("Registration successful")
                if current_user in cart_users:
                    cart_index = cart_users.index(current_user)

                
            elif slkt==2:
                print("Available categories")
                for i in range(len(categories)):
                    print(i+1, ".",categories[i])
                choic=int(input("Enter category number: "))
                if choic>=1 and choic<=len(categories):
                    index=choic-1
                    print('='*50)
                    print(' '*20,categories[index])
                    print('='*50)
                    print(f"{'ID':<5}{'Product Name':<25}{'Price':<10}{'Quantity':<10}")
                    print("-" * 50)
                    for i,(item,price,quantity) in enumerate(
                        zip(items[index],prices[index],quantities[index]),1):
                            print(f"{i:<5}{item:<25}{price:<10}{quantity:<10}")
                else:
                    print("Invalid category number")

            elif slkt==3:
                if cart_index == -1:
                    print("Please register before adding products")
                else:
                    print("Available Categories")
                    for i in range(len(categories)):
                        print(i+1,".",categories[i])
                    choice=int(input("Enter category number: "))
                    if choice>=1 and choice<=len(categories):
                        index=choice-1
                        print("="*50)
                        print(' '*20,categories[index])
                        print("="*50)
                        print(f"{'ID':<5}{'Product Name':<20}{'Price':<10}{'Quantity':<10}")
                        print("-" * 45)
                        for i in range(len(items[index])):
                            print(f"{i+1:<5}{items[index][i]:<20}{prices[index][i]:<10}{quantities[index][i]:<10}")
                        product=int(input("Enter product number: "))
                        if product>=1 and product<=len(items[index]):
                            product_index=product-1
                            print("Product:",items[index][product_index])
                            print("Price:",prices[index][product_index])
                            print("Available:",quantities[index][product_index])
                            cart_quantity=int(input("Enter quantity: "))
                            if cart_quantity<=0:
                                print("Invalid quantity")
                            elif cart_quantity>quantities[index][product_index]:
                                print("Not enough stock available")
                            else:
                                cart_items[cart_index].append(items[index][product_index])
                                cart_prices[cart_index].append(prices[index][product_index])
                                cart_quantities[cart_index].append(cart_quantity)
                                cart_categories[cart_index].append(index)
                                quantities[index][product_index]-=cart_quantity

                                save_products()
                                save_cart()
                                print("Product added to cart successfully")
                        else:
                            print("Invalid product number")
                    else:
                        print("Invalid category number")
                        
                    
            elif slkt==4:
                if cart_index == -1 or len(cart_items[cart_index]) == 0:
                    print("Cart is empty")
                else:
                    print("="*60)
                    print(f"{'Your Cart':^60}")
                    print("="*60)
                    for i in range(len(cart_items[cart_index])):
                        print(f"{i+1:<5}{cart_items[cart_index][i]:<20}{cart_prices[cart_index][i]:<10}{cart_quantities[cart_index][i]:<10}")
                    product=int(input("Enter cart item number to remove: "))
                    if product>=1 and product<=len(cart_items[cart_index]):
                        item_index=product-1
                        product_name=cart_items[cart_index][item_index]
                        quantity=cart_quantities[cart_index][item_index]
                        category_index=cart_categories[cart_index][item_index]
                        if product_name in items[category_index]:
                            product_index=items[category_index].index(product_name)
                            quantities[category_index][product_index]+=quantity
                            save_products()
                        cart_items[cart_index].pop(item_index)
                        cart_prices[cart_index].pop(item_index)
                        cart_quantities[cart_index].pop(item_index)
                        cart_categories[cart_index].pop(item_index)
                        save_cart()
                        print("Product removed from cart successfully")
                    else:
                        print("Invalid cart item")

        
            elif slkt==5:
                if cart_index==-1 or len(cart_items[cart_index]) == 0:
                    print("Cart is empty")
                else:
                    print("=" * 60)
                    print(f"{'YOUR CART':^60}")
                    print("=" * 60)
                    print(f"{'Product Name':<20}{'Price':<10}{'Quantity':<10}{'Total':<10}")
                    print("-"*60)
                    total_amount = 0
                    for item,price,quantity in zip(
                        cart_items[cart_index],
                        cart_prices[cart_index],
                        cart_quantities[cart_index]
                    ):
                        total = price * quantity
                        print(f"{item:<20}{price:<10}{quantity:<10}{total:<10}")
                        total_amount = total_amount + total
                    print("-" * 60)
                    print("Total Amount:", total_amount)
                        
                    
            elif slkt == 6:
                if cart_index == -1:
                    print("Please register before checkout")

                elif len(cart_items[cart_index]) == 0:
                    print("Cart is empty")

                else:
                    total_amount = 0

                    for i in range(len(cart_items[cart_index])):
                        total = cart_prices[cart_index][i] * cart_quantities[cart_index][i]
                        total_amount = total_amount + total

                    print("=" * 50)
                    print("Total Amount:", total_amount)
                    print("=" * 50)

                    confirm = input("Do you want to checkout (YES/NO): ")

                    if confirm.lower() == "yes":
                        order_list.append(cart_items[cart_index].copy())

                        save_orders(cart_index)

                        cart_items[cart_index].clear()
                        cart_prices[cart_index].clear()
                        cart_quantities[cart_index].clear()
                        cart_categories[cart_index].clear()
                        save_cart()
                        print("Order placed successfully")
                        print("Thank you for shopping")
                        print("Happy Shopping")

                    else:
                        print("Checkout cancelled")

            elif slkt==7:
                if current_user=="":
                    print("please register first")
                else:
                    view_my_orders()
            elif slkt==8:
                print("Exiting\nThank You")
                user_running=False
            else:
                print("Invaild option")
        
    elif choose==3:
        print( )
        print("Thank you for shopping")
        print("Vist Again!!")
        running=False
    else:
        print("Invalid option")
