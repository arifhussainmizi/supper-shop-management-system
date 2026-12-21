from data import products_dic, DEFAULT_MESSAGE, find_product, get_product_identity

# FUNCTION: Add a new product
def add_product():
    print("\n--- Add New product ---")
    product_id = input("Enter product ID: ").strip()

    if not product_id:
        print("product ID cannot be empty.")
        return
    if find_product(product_id) is not None:
        print("This product ID already exists!")
        return

    name = input("Enter Product Name Name: ").strip()
    department = input("Enter Product catagory: ").strip()

    try:
        discount_price = int(input("Enter discount_price: "))
        price = float(input("Enter price (0-100): "))

        if discount_price <= 0 or not 0 <= price <= 100:
            print("Invalid discount_price or price.")
            return

    except ValueError:
        print("Please enter valid numeric values.")
        return

    # DICTIONARY: Store one product's information
    product = {
        "id": product_id,
        "name": name,
        "discount_price": discount_price,
        "department": department,
        "price": price
    }

    # LIST: Add the dictionary to the list
    products_dic.append(product)

    print("product added successfully!")
