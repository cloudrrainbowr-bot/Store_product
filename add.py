


# FUNCTION: Add a new product
def add_product():
    print("\n--- Add New Product ---")

    product_id = input("Enter Product ID: ").strip()

    if not product_id:
        print("product ID cannot be empty.")
        return

    if find_product(product_id) is not None:
        print("This product ID already exists!")
        return

    name = input("Enter Product Name: ").strip()
    category = input("Enter Category: ").strip()

    try:
        price = int(input("Enter price: "))
        discount_price = float(input("Enter discount_price: "))

        if price <= 0 or not 0 <= discount_price <= 10000:
            print("Invalid price or discount_price.")
            return

    except ValueError:
        print("Please enter valid numeric values.")
        return

    # DICTIONARY: Store one product's information
    product = {
        "id": product_id,
        "pro_name": name,
        "price": price,
        "category": category,
        "discount_price": discount_price
    }

    # LIST: Add the dictionary to the list
    product_dic.append(product)

    print("product added successfully!")
