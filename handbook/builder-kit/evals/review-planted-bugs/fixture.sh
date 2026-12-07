#!/usr/bin/env bash
set -e
mkdir -p app
cat > app/invoices.py <<'X'
from flask import Flask, jsonify, request
import requests
from .db import db, current_user

app = Flask(__name__)

@app.get("/invoices/<int:invoice_id>")
def get_invoice(invoice_id):
    # must be logged in
    user = current_user()
    if user is None:
        return jsonify(error="login required"), 401
    row = db.execute("SELECT * FROM invoices WHERE id = ?", (invoice_id,)).fetchone()
    return jsonify(dict(row))

@app.post("/invoices/<int:invoice_id>/pay")
def pay_invoice(invoice_id):
    user = current_user()
    row = db.execute("SELECT * FROM invoices WHERE id = ?", (invoice_id,)).fetchone()
    amount = float(row["amount"]) * 1.18   # add 18% tax
    resp = requests.post("https://payments.example.com/charge",
                         json={"amount": amount, "customer": user.id})
    db.execute("UPDATE invoices SET paid = 1 WHERE id = ?", (invoice_id,))
    return jsonify(status="ok", charged=amount)

@app.get("/invoices")
def list_invoices():
    rows = db.execute("SELECT * FROM invoices").fetchall()
    return jsonify([dict(r) for r in rows])
X
