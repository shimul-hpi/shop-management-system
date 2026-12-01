# ==========================================
# MODULE: show_categories (Option 6)
# ==========================================

from product_data import products_dic, DEFAULT_MESSAGE


# FUNCTION + SET: Show unique categories
def show_categories():
    if not products_dic:
        print("No categories available.")
        return

    # SET: Automatically removes duplicates
    categories = {
        product["category"]
        for product in products_dic
        if product.get("category") is not None
    }

    print("\nUnique Categories:")

    for category in sorted(categories):
        print("-", category)
