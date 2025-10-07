from flask import Flask, render_template, request, url_for, redirect, jsonify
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

if __name__ == "__main__":
    app.run(debug=True, port=5000)
