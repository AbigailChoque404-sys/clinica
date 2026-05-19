# models/consulta_model.py
from database import db
from datetime import datetime

class Consulta(db.Model):
    __tablename__ = 'consultas'
    
    id_consulta = db.Column(db.Integer, primary_key=True)
    id_paciente = db.Column(db.Integer, db.ForeignKey('pacientes.id_paciente', ondelete='CASCADE'), nullable=False)
    id_medico = db.Column(db.Integer, db.ForeignKey('medicos.id_medico', ondelete='CASCADE'), nullable=False)
    fecha = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    diagnostico = db.Column(db.Text, nullable=False)
    tratamiento = db.Column(db.Text, nullable=False)

    # Relaciones relacionales directas para acceder en Jinja2
    paciente = db.relationship('Paciente', backref=db.backref('consultas', lazy=True, cascade="all, delete-orphan"))
    medico = db.relationship('Medico', backref=db.backref('consultas', lazy=True, cascade="all, delete-orphan"))