from extensions import db
from datetime import datetime


class Node(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(50), unique=True, nullable=False)


class Edge(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    source = db.Column(db.String(50), nullable=False)
    destination = db.Column(db.String(50), nullable=False)
    latency = db.Column(db.Float, nullable=False)


class RouteHistory(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    source = db.Column(db.String(50))
    destination = db.Column(db.String(50))
    total_latency = db.Column(db.Float)
    path = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)