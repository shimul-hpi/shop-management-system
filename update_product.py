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
        marks = float(input("Enter New Marks (0-100): "))

        if not 0 <= marks <= 100:
            print("Marks must be between 0 and 100.")
            return

    except ValueError:
        print("Please enter a valid number.")
        return

    product["marks"] = marks
    print("Marks updated successfully!")
