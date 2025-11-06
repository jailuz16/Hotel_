from . import db
from flask_login import UserMixin
from datetime import datetime

class Guest(db.Model, UserMixin):
    __tablename__ = 'guest'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(120), unique=True, nullable=False)
    pwd = db.Column(db.String(128), nullable=False)
    joined = db.Column(db.DateTime, default=datetime.utcnow)

class Category(db.Model):
    __tablename__ = 'category'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(50))
    beds = db.Column(db.Integer)
    rate = db.Column(db.Float)

class Unit(db.Model):
    __tablename__ = 'unit'
    id = db.Column(db.Integer, primary_key=True)
    code = db.Column(db.String(20), unique=True)
    category_id = db.Column(db.Integer, db.ForeignKey('category.id'))
    category = db.relationship('Category', backref='units')

class Reservation(db.Model):
    __tablename__ = 'reservation'
    id = db.Column(db.Integer, primary_key=True)
    guest_id = db.Column(db.Integer, db.ForeignKey('guest.id'))
    unit_id = db.Column(db.Integer, db.ForeignKey('unit.id'))
    start = db.Column(db.Date)
    finish = db.Column(db.Date)
    state = db.Column(db.String(20), default='booked')
    created = db.Column(db.DateTime, default=datetime.utcnow)

class Transaction(db.Model):
    __tablename__ = 'transaction'
    id = db.Column(db.Integer, primary_key=True)
    reservation_id = db.Column(db.Integer, db.ForeignKey('reservation.id'))
    total = db.Column(db.Float)
    channel = db.Column(db.String(50))
    status = db.Column(db.String(20), default='simulated')
    created = db.Column(db.DateTime, default=datetime.utcnow)
