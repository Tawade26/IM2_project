from flask import *


app = Flask(__name__)


@app.route("/")
def index():
    return redirect(url_for("register"))


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        lname = request.form.get("last_name", "")
        fname = request.form.get("first_name", "")
        sex = request.form.get("sex", "")
        institution = request.form.get("institution", "PSU")
        email = request.form.get("email", "")

        return render_template("output.html", last_name=lname, first_name=fname, sex=sex, institution=institution, email=email)
        

    return render_template("register.html")


if __name__ == "__main__":
    app.run(debug=True)


