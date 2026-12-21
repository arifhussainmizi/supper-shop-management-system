from data import products_dic, DEFAULT_MESSAGE, find_product, get_product_identity

# FUNCTION: Display all products
def display_products():
    if not products_dic:
        print("No product records available.")
        return

    print("\n========== product LIST ==========")

    for product in products_dic:
        identity = get_product_identity(product)

        print(
            f"ID: {identity[0]} | "
            f"Name: {identity[1]} | "
            f"Department: "
            f"{product.get('department', DEFAULT_MESSAGE)} | "
            f"price: {product.get('price', DEFAULT_MESSAGE)}"
        )