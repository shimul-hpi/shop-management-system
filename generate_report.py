# ==========================================
# MODULE: generate_report (Option 7)
# ==========================================

from product_data import get_product_identity, products_dic, DEFAULT_MESSAGE 

# FUNCTION: Generate report
def generate_report():
    if not products_dic:
        print("No records available for the report.")
        return

    total_marks = sum(
        product.get("marks", 0)
        for product in products_dic
    )

    average_marks = total_marks / len(products_dic)

    # SET: Count unique categories
    categories = {
        product["category"]
        for product in products_dic
        if product.get("category") is not None
    }

    print("\n========== STUDENT REPORT ==========")
    print("Total Students:", len(students_dic))
    print("Total Departments:", len(departments))
    print(f"Average Marks: {average_marks:.2f}")

    top_student = max(
        students_dic,
        key=lambda student: student.get("marks", 0)
    )

    print("Top Student:", top_student["name"])
    print("Top Marks:", top_student["marks"])
