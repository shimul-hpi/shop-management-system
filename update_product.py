# ==========================================
# MODULE: update_product (Option 3)
# ==========================================

from product_data import find_product, DEFAULT_MESSAGE, get_product_identity, products_dic


# FUNCTION: Update product information
def update_product():
    product_id = input("Enter Product ID: ").strip()
    product = find_product(product_id)

    if product is None:
        print(DEFAULT_MESSAGE)
        return

    try:
        price = float(input("Enter New Price : "))

        if not 0 <= marks:
            print("Marks must be 0 or Large.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    product["price"] = price
    print("Price updated successfully!")
