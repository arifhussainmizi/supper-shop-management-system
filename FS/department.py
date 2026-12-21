from data import products_dic, DEFAULT_MESSAGE, find_product, get_product_identity
# FUNCTION + SET: Show unique catagory
def show_catagory():
    if not products_dic:
        print("No catagory available.")
        return

    # SET: Automatically removes duplicates
    catagory = {
        product["department"]
        for product in products_dic
        if product.get("department")
    }

    print("\nUnique catagory:")

    for department in sorted(catagory):
        print("-", department)
