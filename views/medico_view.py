# views/medico_view.py
from flask import Blueprint, render_template, redirect, url_for, request, flash
from database import db
from models.medico_model import Medico

medico_blueprint = Blueprint('medico', __name__)

@medico_blueprint.route('/medicos', methods=['GET'])
def listar_medicos():
    medicos = Medico.query.all()
    return render_template('medicos/index.html', medicos=medicos)

@medico_blueprint.route('/medicos/crear', methods=['POST'])
def crear_medico():
    nombre = request.form.get('nombre')
    especialidad = request.form.get('especialidad')
    telefono = request.form.get('telefono')
    correo = request.form.get('correo')

    nuevo = Medico(nombre=nombre, especialidad=especialidad, telefono=telefono, correo=correo)
    try:
        db.session.add(nuevo)
        db.session.commit()
        flash(f'Dr(a). {nombre} registrado con éxito.', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error al dar de alta al médico.', 'danger')
    return redirect(url_for('medico.listar_medicos'))

@medico_blueprint.route('/medicos/editar/<int:id>', methods=['POST'])
def editar_medico(id):
    medico = Medico.query.get_or_404(id)
    medico.nombre = request.form.get('nombre')
    medico.especialidad = request.form.get('especialidad')
    medico.telefono = request.form.get('telefono')
    medico.correo = request.form.get('correo')
    try:
        db.session.commit()
        flash('Ficha del médico actualizada.', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error al actualizar los datos.', 'danger')
    return redirect(url_for('medico.listar_medicos'))

@medico_blueprint.route('/medicos/eliminar/<int:id>', methods=['POST'])
def eliminar_medico(id):
    medico = Medico.query.get_or_404(id)
    try:
        db.session.delete(medico)
        db.session.commit()
        flash('Médico dado de baja (sus citas ligadas se eliminaron).', 'warning')
    except Exception as e:
        db.session.rollback()
        flash('No se pudo procesar la baja.', 'danger')
    return redirect(url_for('medico.listar_medicos'))