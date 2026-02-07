import vault.backend.logic as logic
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

passwords = logic.load_data()

@app.route("/")
def index():
    return render_template("index.html", passwords=passwords)

@app.route("/add_password", methods=["POST"])
def add_password():
    name = request.form["name"]
    pwd = request.form["pwd"]
    logic.add_password(passwords, name, pwd)
    logic.save_data(passwords)

    return redirect(url_for("index"))

@app.route("/generate_password", methods=["POST"])
def generate_password():
    name = request.form["name"]
    length = int(request.form["length"])
    include_letters = "include_letters" in request.form
    include_numbers = "include_numbers" in request.form
    include_symbols = "include_symbols" in request.form

    logic.generate_password(passwords, name, length, include_letters, include_numbers, include_symbols)
    logic.save_data(passwords)

    return redirect(url_for("index"))

@app.route("/delete_password", methods=["POST"])
def delete_password():
    name = request.form["name"]
    logic.delete_password(passwords, name, None)
    logic.save_data(passwords)

    return redirect(url_for("index"))

@app.route("/change_password", methods=["POST"])
def change_password():
    name = request.form["name"]
    new_pwd = request.form["new_pwd"]
    logic.change_password(passwords, name, None, new_pwd)
    logic.save_data(passwords)

    return redirect(url_for("index"))

@app.route("/view_passwords", methods=["POST"])
def view_passwords():
    name = request.form["name"]
    return render_template("index.html", passwords=passwords, view_name=name)

if __name__ == "__main__":
    app.run(debug=True)
