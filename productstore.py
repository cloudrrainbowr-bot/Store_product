product_dic = [
    {
        "id": "S101",
        "pro_name": "T-shirt",
        "price": 700,
        "category": "Men",
        "discount_price": 525,
    },
    {
        "id": "S102",
        "pro_name": "Abaya",
        "price": 1700,
        "category": "Women",
        "discount_price": 1275,
    },
    {
        "id": "S103",
        "pro_name": "Bag",
        "price": 900,
        "category": "Accessories",
        "discount_price": 625,
    },
]

# Fixed message for missing data
DEFAULT_MESSAGE = "Data Not Available"


# FUNCTION: Find student by ID
def find_product(product_id):
    for product in product_dic:
        if product["id"].lower() == product_id.lower():
            return product

    return None


# FUNCTION + TUPLE: Return fixed identity information
def get_product_identity(product):
    return (product["id"], product["pro_name"])
