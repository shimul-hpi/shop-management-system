# ==========================================
# MODULE: display_products (Option 5)
# ==========================================

from product_data import get_product_identity, products_dic, DEFAULT_MESSAGE


# FUNCTION: Display all products.

def display_products():
    if not products_dic:
        print("No product records available.")
        return

    print("\n========== PRODUCT LIST ==========")

    for product in products_dic:
        identity = get_product_identity(product)

        print(
            f"ID: {identity[0]} | "
            f"Name: {identity[1]} | "
            f"Category: "
            f"{product.get('category', DEFAULT_MESSAGE)} | "
            f"Price: {product.get('price', DEFAULT_MESSAGE)}"
        )
