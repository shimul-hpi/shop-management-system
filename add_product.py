# ==========================================
# MODULE: add_product (Option 1)
# ==========================================
from product_data import products_dic, find_product, DEFAULT_MESSAGE

# FUNCTION: Add a new product
def add_product():
    print("\n--- Add New Product ---")

    product_id = input("Enter Product ID: ").strip()

    if not product_id:
        print("Product ID cannot be empty.")
        return

    if find_product(product_id) is not None:
        print("This Product ID already exists!")
        return

    name = input("Enter Name: ").strip()
    department = input("Enter Department: ").strip()
    category = input("Enter Category: ").strip()

    try:
        price = int(input("Enter original price: "))
        discount_price = float(input("Enter discount price: "))

        if price <= 0 or discount_price < 0:
            print("Invalid price values.")
            return

    except ValueError:
        print("Please enter valid numeric values.")
        return

    # DICTIONARY: Store one product's information
    product = {
        "id": product_id,
        "name": name,
        "price": price,
        "discount_price": discount_price,
        "category": category,
    }

    # LIST: Add the dictionary to the list
    products_dic.append(product)

    print("Product added successfully!")
