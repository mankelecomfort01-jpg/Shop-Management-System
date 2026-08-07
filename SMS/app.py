from flask import Flask, render_template, redirect, request, session, jsonify
from cs50 import SQL
from flask_session import Session


app = Flask(__name__)

db = SQL("sqlite:///shop_database.db")

app.config["PERMENENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

@app.route("/")
def index():
    return render_template("index_with_java.html")

@app.route("/add_item_form", methods=["GET", "POST"])
def add_item_form():
    return render_template("index.html")

@app.route("/plot_inputs", methods=["GET", "POST"])
def plot_inputs():
    return render_template("plot.html")

@app.route("/add_item", methods=["GET", "POST"])
def add_item():
    
    if "add_items" not in session:
        session['add_items'] = []

    if request.method =="POST":
        name = request.form.get("name")
        stock = request.form.get("stock")
        purchase = request.form.get("purchase_price")
        selling = request.form.get("selling_price")
        
        new_id = db.execute("INSERT INTO stock (name, stock, purchase_price, selling_price) values(?,?,?,?)", name, stock, purchase, selling)
        added_items = db.execute("SELECT * FROM stock WHERE id = ?", new_id)[0]
        return render_template("confirm.html", to_add_items=added_items)

    

@app.route("/plot", methods=["GET", "POST"])
def plot():

    if request.method == "POST":

        selected = []
        totals = []
        items = request.form.getlist("category")

        for item in items:

            selected.append(item)

            selected = db.execute("SELECT SUM(stock) as total from stock where name =?", item)
            totals.append(selected[0]["total"])
        

    return render_template("graph.html", items=items, totals=totals)


@app.route("/seach", methods=["GET", "POST"]) # I intentionally misspelled the route to test the search functionality. The correct route should be "/search".
def search():
    
    query = "%" + request.args.get("q") + "%"
    products = db.execute("SELECT * FROM stock WHERE name LIKE ?", query)
    return render_template("search.html", products=products)

# This is because I want to modify the search route to return a JSON response instead of rendering a template. This will allow the frontend to handle the search results dynamically, which is useful for implementing features like autocomplete or live search suggestions.
# This is handle empty search queries by returning an empty list of products when the search query is empty. This prevents unnecessary database queries and ensures that the frontend can handle the case where no search term is provided.
@app.route("/search", methods=["GET"])
def search_json():
    query = request.args.get("q")
    if query:
        products = db.execute("SELECT * FROM stock WHERE name LIKE ?", "%" + query + "%")
    else:
        products = []
    return jsonify(products)
        


