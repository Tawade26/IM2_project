from flask import Flask, redirect, render_template, request, flash
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = "sercret_ngani"

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'crud_student_db'

app.config['MYSQL_CURSORCLASS'] = 'DictCursor'
mysql = MySQL(app)


# ~~~~~~~~~~~~~~~~~~~ DISPLAY ROUTE ~~~~~~~~~~~~~~~~~~~ #
@app.route("/")
def index():
    cursor = mysql.connection.cursor()
    sql = "select * from student"
    cursor.execute(sql)
    data = cursor.fetchall()
    cursor.close()
    return render_template("template.html", data=data)

# ~~~~~~~~~~~~~~~~~~~ ADD ROUTE ~~~~~~~~~~~~~~~~~~~ #
@app.route("/add", methods=['POST'])
def insert():
    if request.method == "POST":
        name = request.form['name']
        dept = request.form['dept']
        gender = request.form['gender']
        cursor = mysql.connection.cursor()
        sql = "insert into student(name, sex, department) values(%s, %s, %s)"
        cursor.execute(sql, (name, gender, dept))
        mysql.connection.commit()
        cursor.close()
        flash("Record Added Successfully")
    return render_template("add.html")


@app.route("/edit", methods=['POST'])
def edit():
    if request.method == "POST":
        name = request.form['name']
        dept = request.form['dept']
        gender = request.form['gender']
        cursor = mysql.connection.cursor()
        sql = "update student set name=%s, sex=%s, department=%s where id=%s"
        cursor.execute(sql, (name, gender, dept, id))
        mysql.connection.commit()
        cursor.close()
        flash("Record Updated Successfully")
    return render_template("edit.html")


if __name__=='__main__':
    app.run(debug=True)



