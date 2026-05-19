# views/consulta_view.py
from flask import Blueprint, render_template, redirect, url_for, request, flash
from database import db
from models.consulta_model import Consulta
from models.medico_model import Medico
from models.paciente_model import Paciente
from datetime import datetime

consulta_blueprint = Blueprint('consulta', __name__)

@consulta_blueprint.route('/consultas', methods=['GET'])
def listar_consultas():
    consultas = Consulta.query.order_by(Consulta.fecha.desc()).all()
    pacientes = Paciente.query.all()
    medicos = Medico.query.all()
    return render_template('consultas/index.html', consultas=consultas, pacientes=pacientes, medicos=medicos)

@consulta_blueprint.route('/consultas/crear', methods=['POST'])
def crear_consulta():
    id_paciente = request.form.get('id_paciente')
    id_medico = request.form.get('id_medico')
    fecha_str = request.form.get('fecha')
    diagnostico = request.form.get('diagnostico')
    tratamiento = request.form.get('tratamiento')

    try:
        fecha_objeto = datetime.strptime(fecha_str, '%Y-%m-%dT%H:%M')
        nueva_cita = Consulta(
            id_paciente=int(id_paciente),
            id_medico=int(id_medico),
            fecha=fecha_objeto,
            diagnostico=diagnostico,
            tratamiento=tratamiento
        )
        db.session.add(nueva_cita)
        db.session.commit()
        flash('¡Cita agendada correctamente!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al procesar la cita: {str(e)}', 'danger')

    return redirect(url_for('consulta.listar_consultas'))

@consulta_blueprint.route('/consultas/editar/<int:id>', methods=['POST'])
def editar_consulta(id):
    cita = Consulta.query.get_or_404(id)
    cita.diagnostico = request.form.get('diagnostico')
    cita.tratamiento = request.form.get('tratamiento')
    try:
        db.session.commit()
        flash('Historial clínico modificado con éxito.', 'success')
    except Exception as e:
        db.session.rollback()
        flash('Error al actualizar las observaciones.', 'danger')
    return redirect(url_for('consulta.listar_consultas'))

@consulta_blueprint.route('/consultas/eliminar/<int:id>', methods=['POST'])
def eliminar_consulta(id):
    cita = Consulta.query.get_or_404(id)
    try:
        db.session.delete(cita)
        db.session.commit()
        flash('Cita médica cancelada.', 'warning')
    except Exception as e:
        db.session.rollback()
        flash('Error al cancelar la cita.', 'danger')
    return redirect(url_for('consulta.listar_consultas'))