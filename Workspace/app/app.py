from flask import Flask, render_template, request, redirect, url_for
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = "PatricioReyYSusRedonditosDeRicota"

app.config["MYSQL_HOST"] = "localhost"
app.config["MYSQL_USER"] = "root"
app.config["MYSQL_PASSWORD"] = "NikoStasyszyn"
app.config["MYSQL_DB"] = "App_Cobro"

connection = MySQL(app)


@app.route("/")
def main():
    return render_template("main.html")


@app.route("/laptops")
def laptops():
    return render_template("laptops.html")

@app.route("/phones")
def phones():
    return render_template("phones.html")


@app.route("/keyboards")
def keyboards():
    return render_template("keyboards.html")

@app.route('/comprar', methods=['POST'])
def comprar():
    producto = request.form['producto']
    cantidad = request.form['cantidad']
    pago = request.form['pago']
    return f"Compra realizada: {producto} x{cantidad} - Pago: {pago}"

@app.route("/login")
def login():
    return render_template("login.html")

@app.route("/signup")
def signup():
    return render_template("signup.html")

if __name__ == "__main__":
    app.run(debug=True, port=5000)
