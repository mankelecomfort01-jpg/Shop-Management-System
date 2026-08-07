from flask import Flask, render_template, redirect, request, session
from cs50 import SQL
from flask_session import Session


app = Flask(__name__)

db = SQL("sqlite:///shop_database.db")

app.config["PERMENENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/add_item", methods=["GET", "POST"])
def add_item():
    
    if "add_items" not in session:
        session['add_items'] = []

    if request.method =="POST":
        item = request.form.get("name")

        if item:
            session["add_items"].append(item)
        return redirect("/add_item")
        # return render_template("confirm.html")
    
    db.execute("INSERT INTO stock (name, stock, purchase_price, selling_price) values(?,?,?,?)", session['add_items'])
    added_items = db.exxecute("SELECT * FROM stokes WHERE name IN (?) ", session['add_items'])
    return render_template("confirm.html", to_add_items=added_items)

    # @app.route("/success")
    # def success():
        
    #     return render_template("success.html", added_items=added_items)


