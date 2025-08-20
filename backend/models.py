from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String, nullable=False, unique = True)
    email = db.Column(db.String, nullable=False, unique=True)
    password = db.Column(db.String, nullable = False)
    activity = db.Column(db.DateTime)


class Admin(db.Model):
    __tablename__ = 'admin'
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String, nullable=False, unique = True)
    password = db.Column(db.String, nullable = False)

class Show(db.Model):
    __tablename__ = 'shows'
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String, nullable = False)
    tags = db.Column(db.String, nullable = False)
    rating = db.Column(db.Float)
    time = db.Column(db.String, nullable = False)
    date = db.Column(db.String)
    price = db.Column(db.Integer, nullable = False)
    desc = db.Column(db.String)
    img_dest = db.Column(db.String)
    seats = db.Column(db.Integer, nullable = False)
    available_seats = db.Column(db.Integer)
    venue_id = db.Column(db.Integer, db.ForeignKey('venues.id'))

class Venue(db.Model):
    __tablename__ = 'venues'
    id = db.Column(db.Integer, primary_key = True)
    name = db.Column(db.String, nullable = False)
    place = db.Column(db.String, nullable = False)
    location = db.Column(db.String, nullable = False)
    capacity = db.Column(db.Integer, nullable = False)

class Booking(db.Model):
    __tablename__ = 'bookings'
    id = db.Column(db.Integer, primary_key = True)
    username = db.Column(db.String,  db.ForeignKey('users.username'))
    show_id = db.Column(db.Integer, nullable = False)
    timing = db.Column(db.String, nullable = False)
    price = db.Column(db.Float, nullable = False)
    number_of_tickets = db.Column(db.Integer)
    venue_name = db.Column(db.String)
    book_time = db.Column(db.DateTime, default=datetime.now())
    