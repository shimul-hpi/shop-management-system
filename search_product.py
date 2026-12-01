# ==========================================
# MODULE: search_product (Option 2)
# ==========================================

from product_data import find_product, get_product_identity, DEFAULT_MESSAGE


# FUNCTION: Search product
def search_product():
    product_id = input("Enter Product ID to search: ").strip()
    product = find_product(product_id)

    if product is None:
        print(DEFAULT_MESSAGE)
        return

    identity = get_product_identity(product)

    print("\n--- Product Found ---")
    print("ID:", identity[0])
    print("Name:", identity[1])
    print("Category:", product.get("category", DEFAULT_MESSAGE))
    print("Price:", product.get("price", DEFAULT_MESSAGE))
    print("Department:",
          product.get("department", DEFAULT_MESSAGE))
    print("Marks:", product.get("marks", DEFAULT_MESSAGE))
