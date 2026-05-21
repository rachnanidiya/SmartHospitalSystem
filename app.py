from flask import Flask, render_template, redirect,request,session
from flask_sqlalchemy import SQLAlchemy
from models import db,User, Doctor, Appointment
from flask_migrate import Migrate

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///hospital.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY']= "secretkey"



db.init_app(app)
migrate = Migrate(app, db)

@app.route("/")
def home():
    return redirect("/login")


# REGISTER
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        user = User(
            name=name,
            email=email,
            password=password
        )

        db.session.add(user)
        db.session.commit()

        return redirect("/login")

    return render_template("register.html")


# LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(
            email=email,
            password=password
        ).first()

        if user:

            session["user_id"] = user.id
            session["user_name"] = user.name

            return redirect("/dashboard")

        return "Invalid Email or Password"

    return render_template("login.html")


# DASHBOARD
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect("/login")

    return render_template(
        "dashboard.html",
        name=session["user_name"]
    )


# LOGOUT
@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")

@app.route("/add-doctor", methods=["GET", "POST"])
def add_doctor():

    if request.method == "POST":

        name = request.form["name"]

        specialization = request.form["specialization"]

        doctor = Doctor(
            name=name,
            specialization=specialization
        )

        db.session.add(doctor)

        db.session.commit()

        return redirect("/doctors")

    return render_template("add_doctors.html")

@app.route("/doctors")
def doctors():

    all_doctors = Doctor.query.all()

    return render_template(
        "doctors.html",
        doctors=all_doctors
    )


if __name__ == "__main__":
    
    app.run(debug=True)