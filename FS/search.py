from data import products_dic, DEFAULT_MESSAGE, find_product, get_product_identity
# FUNCTION: Search product
def search_product():
    product_id = input("Enter product ID to search: ").strip()
    product = find_product(product_id)

    if product is None:
        print(DEFAULT_MESSAGE)
        return

    identity = get_product_identity(product)

    print("\n--- product Found ---")
    print("ID:", identity[0])
    print("Name:", identity[1])
    print("discount_price:", product.get("discount_price", DEFAULT_MESSAGE))
    print("Department:",
          product.get("department", DEFAULT_MESSAGE))
    print("price:", product.get("price", DEFAULT_MESSAGE))

