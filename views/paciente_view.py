# views/paciente_view.py
from flask import Blueprint, render_template, redirect, url_for, request, flash
from database import db
from models.paciente_model import Paciente

paciente_blueprint = Blueprint('paciente', __name__)

@paciente_blueprint.route('/pacientes', methods=['GET'])
def listar_pacientes():
    pacientes = Paciente.query.all()
    return render_template('pacientes/index.html', pacientes=pacientes)

@paciente_blueprint.route('/pacientes/crear', methods=['POST'])
def crear_paciente():
    nombre = request.form.get('nombre')
    edad = request.form.get('edad')
    telefono = request.form.get('telefono')
    direccion = request.form.get('direccion')

    nuevo = Paciente(nombre=nombre, edad=int(edad), telefono=telefono, direccion=direccion)
    try:
        db.session.add(nuevo)
        db.session.commit()
        flash(f'Expediente de {nombre} abierto con éxito.', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error al registrar paciente.', 'danger')
    return redirect(url_for('paciente.listar_pacientes'))

@paciente_blueprint.route('/pacientes/editar/<int:id>', methods=['POST'])
def editar_paciente(id):
    paciente = Paciente.query.get_or_404(id)
    paciente.nombre = request.form.get('nombre')
    paciente.edad = int(request.form.get('edad'))
    paciente.telefono = request.form.get('telefono')
    paciente.direccion = request.form.get('direccion')
    try:
        db.session.commit()
        flash('Datos personales del paciente actualizados.', 'success')
    except Exception as e:
        db.session.rollback()
        flash('No se pudieron guardar los cambios.', 'danger')
    return redirect(url_for('paciente.listar_pacientes'))

@paciente_blueprint.route('/pacientes/eliminar/<int:id>', methods=['POST'])
def eliminar_paciente(id):
    paciente = Paciente.query.get_or_404(id)
    try:
        db.session.delete(paciente)
        db.session.commit()
        flash('Expediente e historial eliminados del sistema.', 'warning')
    except Exception as e:
        db.session.rollback()
        flash('Error al eliminar el expediente.', 'danger')
    return redirect(url_for('paciente.listar_pacientes'))