# ==========================================
# MODULE: delete_product (Option 4)
# ==========================================

from product_data import products_dic, find_product, DEFAULT_MESSAGE


# FUNCTION: Delete product
def delete_product():
    product_id = input("Enter Product ID to delete: ").strip()
    product = find_product(product_id)

    if product is None:
        print(DEFAULT_MESSAGE)
        return

    products_dic.remove(product)
    print("Product deleted successfully!")
