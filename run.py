# run.py
from flask import Flask, redirect, url_for
from database import db
from views.consulta_view import consulta_blueprint
from views.medico_view import medico_blueprint
from views.paciente_view import paciente_blueprint
from models.medico_model import Medico
from models.paciente_model import Paciente
from models.consulta_model import Consulta
from datetime import datetime
import os

app = Flask(__name__)
app.config['SECRET_KEY'] = 'clave_secreta_clinica_mvc_9988'
import os

# Obtiene la ruta absoluta del directorio actual
BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app.config['SECRET_KEY'] = 'clave_secreta_clinica_mvc_9988'
# Nueva configuración con ruta absoluta segura para Windows:
app.config['SQLALCHEMY_DATABASE_URI'] = f"sqlite:///{os.path.join(BASE_DIR, 'instance', 'clinica.db')}"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Unimos la base de datos a la app
db.init_app(app)

# REGISTRO DE TODOS LOS CONTROLADORES (VIEWS)
app.register_blueprint(consulta_blueprint)
app.register_blueprint(medico_blueprint)
app.register_blueprint(paciente_blueprint)

# Ruta inicial que redirige directamente al panel de control
@app.route('/')
def index():
    return redirect(url_for('consulta.listar_consultas'))

# Bloque de inicialización segura
with app.app_context():
    os.makedirs('instance', exist_ok=True)
    db.create_all()
    
    # Inyección de datos semilla si el sistema está vacío
    if not Medico.query.first():
        m1 = Medico(nombre="Carlos Mendoza", especialidad="Cardiología", telefono="555-1234", correo="carlos@clinica.com")
        m2 = Medico(nombre="Elena Rostova", especialidad="Pediatría", telefono="555-5678", correo="elena@clinica.com")
        p1 = Paciente(nombre="Juan Pérez", edad=45, telefono="555-9988", direccion="Av. Principal 123")
        p2 = Paciente(nombre="Sofía Martínez", edad=8, telefono="555-4433", direccion="Calle Central 456")
        
        db.session.add_all([m1, m2, p1, p2])
        db.session.commit()
        
        cita = Consulta(
            id_paciente=p1.id_paciente,
            id_medico=m1.id_medico,
            fecha=datetime.now(),
            diagnostico= "Hipertensión arterial leve por estrés.",
            tratamiento="Reducir consumo de sal, suspender cafeína y reposo por 3 días."
        )
        db.session.add(cita)
        db.session.commit()
        print("[SISTEMA] Base de datos creada e inicializada con registros de prueba.")

if __name__ == '__main__':
    app.run(debug=True, port=5000)