from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()


class User(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))

    email = db.Column(
        db.String(100),
        unique=True
    )

    password = db.Column(db.String(100))

    role = db.Column(
        db.String(20),
        default="patient"
    )


class Doctor(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    name = db.Column(db.String(100))

    specialization = db.Column(db.String(100))


class Appointment(db.Model):

    id = db.Column(db.Integer, primary_key=True)

    patient_id = db.Column(
        db.Integer,
        db.ForeignKey('user.id')
    )

    doctor_id = db.Column(
        db.Integer,
        db.ForeignKey('doctor.id')
    )

    appointment_date = db.Column(db.String(50))

    appointment_time = db.Column(db.String(50))

    status = db.Column(
        db.String(20),
        default="Pending"
    )
    token_number = db.Column(db.Integer)

class QueueStatus(db.Model):

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    doctor_id = db.Column(
        db.Integer,
        db.ForeignKey('doctor.id')
    )

    appointment_date = db.Column(
        db.String(50)
    )

    current_token = db.Column(
        db.Integer,
        default=0
    )