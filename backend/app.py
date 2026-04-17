from flask import Flask, request, jsonify
from db import get_db

app = Flask(__name__)

# ---------------- HOME ----------------
@app.route("/")
def home():
    return "Tkinter Inventory Backend Running"

# ---------------- GET ALL PRODUCTS ----------------
@app.route("/products", methods=["GET"])
def get_products():
    db = get_db()
    cur = db.cursor(dictionary=True)

    cur.execute("SELECT * FROM product")
    data = cur.fetchall()

    return jsonify(data)

# ---------------- ADD PRODUCT ----------------
@app.route("/products", methods=["POST"])
def add_product():
    data = request.json

    db = get_db()
    cur = db.cursor()

    cur.execute(
        "INSERT INTO product(name, quantity, price) VALUES(%s,%s,%s)",
        (data["name"], data["quantity"], data["price"])
    )

    db.commit()
    return jsonify({"message": "Product added"})

# ---------------- UPDATE PRODUCT ----------------
@app.route("/products/<int:id>", methods=["PUT"])
def update_product(id):
    data = request.json

    db = get_db()
    cur = db.cursor()

    cur.execute(
        "UPDATE product SET name=%s, quantity=%s, price=%s WHERE id=%s",
        (data["name"], data["quantity"], data["price"], id)
    )

    db.commit()
    return jsonify({"message": "Updated"})

# ---------------- DELETE PRODUCT ----------------
@app.route("/products/<int:id>", methods=["DELETE"])
def delete_product(id):
    db = get_db()
    cur = db.cursor()

    cur.execute("DELETE FROM product WHERE id=%s", (id,))
    db.commit()

    return jsonify({"message": "Deleted"})

# ---------------- RUN SERVER ----------------
if __name__ == "__main__":
    app.run(debug=True)