from flask import Flask, render_template, request, flash
from flask_mysqldb import MySQL

app = Flask(__name__)
app.secret_key = "sercret_ngani"


@app.route("/")
def index():
    return render_template("template.html")



if __name__=='__main__':
    app.run(debug=True)





















    
# app.config['MYSQL_HOST'] = 'localhost'
# app.config['MYSQL_USER'] = 'root'
# app.config['MYSQL_PASSWORD'] = ''
# app.config['MYSQL_DB'] = 'crud_student_db'

# app.config['MYSQL_CURSORCLASS'] = 'DictCursor'
# mysql = MySQL(app)