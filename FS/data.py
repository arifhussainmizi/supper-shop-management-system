
# ==========================================
# LIST: Store multiple product records
products_dic = [
    {
        "id": "S101",
        "name": "Rahim",
        "discount_price": 21,
        "catagory": "CSE",
        "price": 85
    },
    {
        "id": "S102",
        "name": "Nadia",
        "discount_price": 22,
        "catagory": "EEE",
        "price": 92
    },
    {
        "id": "S103",
        "name": "Karim",
        "discount_price": 21,
        "catagory": "CSE",
        "price": 88
    }
]

# Fixed messdiscount_price for missing data
DEFAULT_MESSAGE = "Data Not Available"

# FUNCTION: Find product by ID
def find_product(product_id):
    for product in products_dic:
        if product["id"].lower() == product_id.lower():
            return product

    return None

# FUNCTION + TUPLE: Return fixed identity information
def get_product_identity(product):
    return (product["id"], product["name"])
