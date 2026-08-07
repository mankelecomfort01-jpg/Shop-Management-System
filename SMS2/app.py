from cs50 import SQL
from flask import Flask, redirect, render_template, request, jsonify

app = Flask(__name__)

# configure cs50 library to use SQLlite database:
db = SQL("sqlite:///shop_management_database.db")

@app.route("/") 
def index():

    return render_template("layout2.html")

#     # categories = db.execute("SELECT * FROM categories")

#     # return render_template("add_category.html", categories=categories)

# @app.route("/add_category", methods=["GET", "POST"])
# def add_category():

#     if request.method == "POST":
#         category_id = request.form.get("category_id")
#         product_name = request.form.get("product_name")
#         purchase_price = request.form.get("purchase_price")
#         selling_price = request.form.get("selling_price")
#         stock = request.form.get("stock")
#         unit = request.form.get("unit")
#         is_active = request.form.get("is_active")

#         subcategory_row = db.execute("SELECT subcategory_id FROM subcategories WHERE category_id = ?", category_id)
#         if not subcategory_row:
#             return jsonify({"success": False, "message": "Please choose a valid category."}), 400

#         subcategory_id = subcategory_row[0]["subcategory_id"]

#         db.execute(
#             "INSERT INTO products (product_name, subcategory_id, purchase_price, selling_price, stock, unit, is_active) VALUES (?, ?, ?, ?, ?, ?, ?)",
#             product_name,
#             subcategory_id,
#             purchase_price,
#             selling_price,
#             stock,
#             unit,
#             is_active,
#         )

#         added_items = db.execute(
#             "SELECT * FROM products WHERE product_name = ? ORDER BY product_id DESC LIMIT 1",
#             product_name,
#         )

#         return jsonify(
#             {
#                 "success": True,
#                 "message": f"Added {product_name} to the database.",
#                 "product": added_items[0] if added_items else None,
#             }
#         )

        # return render_template("add_product.html", category_id=category_id, product_name=product_name, purchase_price=purchase_price, selling_price=selling_price, stock=stock, unit=unit, is_active=is_active)
    # category_id = request.args.get("category_id")

    # 
    # # # Now insert the subcategory_id into the products.
    # db.execute("INSERT INTO products (subcategory_id) VALUES (?)", subcategoriies_id[0]["subcategory_id"])
    # # return render_template("add_product.html", subcategory_id=subcategoriies_id[0]["subcategory_id"])