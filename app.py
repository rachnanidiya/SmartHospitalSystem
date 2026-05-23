from flask import Flask, render_template, redirect,request,session
from flask_sqlalchemy import SQLAlchemy
from models import db,User, Doctor, Appointment, QueueStatus
from flask_migrate import Migrate
from flask import jsonify

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///hospital.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY']= "secretkey"

db.init_app(app)
migrate = Migrate(app, db)

TIME_SLOTS = [

    "09:00 AM",
    "09:30 AM",

    "10:00 AM",
    "10:30 AM",

    "11:00 AM",
    "11:30 AM",

    "12:00 PM",
    "12:30 PM",

    "02:00 PM",
    "02:30 PM",

    "03:00 PM",
    "03:30 PM"
]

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
            session["role"] = user.role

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

@app.route("/book", methods=["GET", "POST"])
def book():

    if "user_id" not in session:
        return redirect("/login")

    doctors = Doctor.query.all()

    selected_doctor = request.args.get("doctor")

    selected_date = request.args.get("date")

    available_slots = TIME_SLOTS.copy()

    # REMOVE BOOKED SLOTS
    if selected_doctor and selected_date:

        booked_appointments = Appointment.query.filter_by(

            doctor_id=selected_doctor,

            appointment_date=selected_date

        ).all()

        booked_slots = []

        for appointment in booked_appointments:

            booked_slots.append(
                appointment.appointment_time
            )

        available_slots = [

            slot for slot in TIME_SLOTS

            if slot not in booked_slots
        ]

    # FINAL BOOKING
    if request.method == "POST":

        doctor_id = request.form["doctor"]

        appointment_date = request.form["date"]

        appointment_time = request.form["time"]

        existing_appointment = Appointment.query.filter_by(

            doctor_id=doctor_id,

            appointment_date=appointment_date,

            appointment_time=appointment_time

        ).first()

        if existing_appointment:

            return "Slot Already Booked"

        # TOKEN LOGIC
        total_appointments = Appointment.query.filter_by(

            doctor_id=doctor_id,

            appointment_date=appointment_date

        ).count()

        next_token = total_appointments + 1

        appointment = Appointment(

            patient_id=session["user_id"],

            doctor_id=doctor_id,

            appointment_date=appointment_date,

            appointment_time=appointment_time,

            status="Pending",

            token_number=next_token
        )

        db.session.add(appointment)

        db.session.commit()

        return redirect("/appointments")

    return render_template(

        "book.html",

        doctors=doctors,

        slots=available_slots,

        selected_doctor=selected_doctor,

        selected_date=selected_date
    )
@app.route("/appointments")
def appointments():

    if "user_id" not in session:
        return redirect("/login")

    user_appointments = Appointment.query.filter_by(
        patient_id=session["user_id"]
    ).all()

    appointment_data = []

    for appointment in user_appointments:

        doctor = Doctor.query.get(
            appointment.doctor_id
        )

        # GET ALL APPOINTMENTS
        all_appointments = Appointment.query.filter_by(

            doctor_id=appointment.doctor_id,

            appointment_date=appointment.appointment_date

        ).order_by(

            Appointment.appointment_time

        ).all()

        # GENERATE TOKENS BASED ON TIME ORDER
        token_number = 1

        for index, appt in enumerate(all_appointments):

            if appt.id == appointment.id:

                token_number = index + 1

        # FIND CURRENT QUEUE
        queue = QueueStatus.query.filter_by(

            doctor_id=appointment.doctor_id,

            appointment_date=appointment.appointment_date

        ).first()

        current_token = 0

        if queue:

            current_token = queue.current_token

        # PATIENTS AHEAD
        patients_ahead = (

            token_number

            -

            current_token

            -

            1
        )

        if patients_ahead < 0:

            patients_ahead = 0

        appointment_data.append({

            "id": appointment.id,

            "doctor_name": doctor.name,

            "specialization": doctor.specialization,

            "date": appointment.appointment_date,

            "time": appointment.appointment_time,

            "status": appointment.status,

            "token": token_number,

            "current_token": current_token,

            "patients_ahead": patients_ahead,
            "estimated_wait": patients_ahead * 10
        })

    return render_template(

        "appointments.html",

        appointments=appointment_data
    )
@app.route("/manage-appointments")
def manage_appointments():

    if "user_id" not in session:
        return redirect("/login")

    user = User.query.get(session["user_id"])

    if user.role != "admin":
        return "Access Denied"

    appointments = Appointment.query.all()

    appointment_data = []

    for appointment in appointments:

        patient = User.query.get(
            appointment.patient_id
        )

        doctor = Doctor.query.get(
            appointment.doctor_id
        )

        appointment_data.append({

            "id": appointment.id,

            "patient_name": patient.name,

            "doctor_name": doctor.name,

            "specialization": doctor.specialization,

            "date": appointment.appointment_date,

            "time": appointment.appointment_time,

            "status": appointment.status,
            "doctor_id": appointment.doctor_id
        })

    return render_template(
        "manage_appointments.html",
        appointments=appointment_data
        
    )

@app.route("/approve/<int:id>")
def approve(id):

    if "user_id" not in session:
        return redirect("/login")

    user = User.query.get(session["user_id"])

    if user.role != "admin":
        return "Access Denied"

    appointment = Appointment.query.get(id)

    appointment.status = "Approved"

    db.session.commit()

    return redirect("/manage-appointments")

@app.route("/reject/<int:id>")
def reject(id):

    if "user_id" not in session:
        return redirect("/login")

    user = User.query.get(session["user_id"])

    if user.role != "admin":
        return "Access Denied"

    appointment = Appointment.query.get(id)

    appointment.status = "Rejected"

    db.session.commit()

    return redirect("/manage-appointments")

@app.route("/cancel/<int:id>")
def cancel(id):

    if "user_id" not in session:
        return redirect("/login")

    appointment = Appointment.query.get(id)

    # SECURITY CHECK
    if appointment.patient_id != session["user_id"]:
        return "Access Denied"

    db.session.delete(appointment)

    db.session.commit()

    return redirect("/appointments")

@app.route("/queue-control/<int:doctor_id>/<date>")
def queue_control(doctor_id, date):

    if "user_id" not in session:
        return redirect("/login")

    user = User.query.get(
        session["user_id"]
    )

    if user.role != "admin":
        return "Access Denied"

    # FIND QUEUE
    queue = QueueStatus.query.filter_by(

        doctor_id=doctor_id,

        appointment_date=date

    ).first()

    # CREATE QUEUE
    if not queue:

        queue = QueueStatus(

            doctor_id=doctor_id,

            appointment_date=date,

            current_token=0
        )

        db.session.add(queue)

        db.session.commit()

    # GET APPROVED APPOINTMENTS
    appointments = Appointment.query.filter_by(

        doctor_id=doctor_id,

        appointment_date=date,

        status="Approved"

    ).order_by(

        Appointment.appointment_time

    ).all()

    # STOP IF NO PATIENTS
    if len(appointments) == 0:

        return redirect("/manage-appointments")

    # COMPLETE FIRST PATIENT
    appointment = appointments[0]

    appointment.status = "Completed"

    # MOVE QUEUE
    queue.current_token += 1

    db.session.commit()

    return redirect("/manage-appointments")
from datetime import date

@app.route("/live-queue")
def live_queue():

    queues = QueueStatus.query.all()

    queue_data = []

    today = str(date.today())

    for queue in queues:

        doctor = Doctor.query.get(
            queue.doctor_id
        )

        # SKIP INVALID DOCTORS
        if not doctor:
            continue

        # SKIP OLD QUEUES
        if queue.appointment_date < today:
            continue

        # SKIP UNUSED QUEUES
        if queue.current_token == 0:
            continue

        queue_data.append({

            "doctor_name": doctor.name,

            "date": queue.appointment_date,

            "current_token": queue.current_token
        })

    return render_template(

        "live_queue.html",

        queues=queue_data
    )
if __name__ == "__main__":
    
    app.run(debug=True)