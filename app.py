from flask import Flask, render_template, request, redirect, url_for, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
import MySQLdb
import datetime

app = Flask(__name__)
app.secret_key = '0n*We<UnfPq<FvN' # ¡Cambia esto en producción!

# Configuración de la base de datos
db_config = {
    'host': "127.0.0.1",
    'user': "root",
    'passwd': "admin4B", # ¡Asegúrate de cambiar esto!
    'db': "citas_programadas"
}

def get_db_connection():
    return MySQLdb.connect(**db_config)

@app.route('/')
def index():
    if 'loggedin' in session:
        return redirect(url_for('appointments'))
    return render_template('login_reg.html')

# --- Lógica de Registro ---
@app.route('/register', methods=['POST'])
def register():
    email = request.form['email']
    name = request.form['name'] # Obtener el nuevo campo 'name'
    password = request.form['password']
    confirm_pw = request.form['confirm_pw']

    if not email or not name or not password or not confirm_pw:
        flash('Todos los campos son obligatorios.')
        return redirect(url_for('index'))
    
    if password != confirm_pw:
        flash('Las contraseñas no coinciden.')
        return redirect(url_for('index'))
    
    hashed_password = generate_password_hash(password)
    
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        # Actualizar la consulta para incluir el nombre
        cursor.execute("INSERT INTO users (email, name, password_hash) VALUES (%s, %s, %s)", (email, name, hashed_password))
        conn.commit()
        flash('Registro exitoso. ¡Ahora puedes iniciar sesión!')
    except MySQLdb.IntegrityError:
        flash('Este email ya está registrado.')
    except Exception as e:
        flash('Ocurrió un error al registrarse: ' + str(e))
    finally:
        cursor.close()
        conn.close()

    return redirect(url_for('index'))

# --- Lógica de Login ---
@app.route('/login', methods=['POST'])
def login():
    email = request.form['email']
    password = request.form['password']
    
    if not email or not password:
        flash('Todos los campos son obligatorios.')
        return redirect(url_for('index'))

    conn = get_db_connection()
    cursor = conn.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    user = cursor.fetchone()
    cursor.close()
    conn.close()

    if user and check_password_hash(user['password_hash'], password):
        session['loggedin'] = True
        session['id'] = user['id']
        session['name'] = user['name'] 
        session['email'] = user['email']
        return redirect(url_for('appointments'))
    else:
        flash('Email o contraseña incorrectos.')
        return redirect(url_for('index'))

@app.route('/logout')
def logout():
    session.pop('loggedin', None)
    session.pop('id', None)
    session.pop('name', None)
    session.pop('email', None)
    return redirect(url_for('index'))

# --- Lógica de Citas (Cinturón Negro) ---
@app.route('/appointments')
def appointments():
    if 'loggedin' not in session:
        return redirect(url_for('index'))
    
    conn = get_db_connection()
    cursor = conn.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute("SELECT * FROM appointments WHERE user_id = %s ORDER BY date ASC", (session['id'],))
    all_appointments = cursor.fetchall()
    cursor.close()
    conn.close()

    today = datetime.date.today()
    upcoming_appointments = [app for app in all_appointments if app['date'] >= today]
    past_appointments = [app for app in all_appointments if app['date'] < today]
    
    return render_template('appointments.html', 
                           upcoming_appointments=upcoming_appointments, 
                           past_appointments=past_appointments)

# --- Lógica para Añadir Cita ---
@app.route('/add_appointment', methods=['GET', 'POST'])
def add_appointment():
    if 'loggedin' not in session:
        return redirect(url_for('index'))

    if request.method == 'POST':
        task = request.form['task']
        date_str = request.form['date']
        status = 'Pending' # Por defecto, una nueva cita es 'Pending'

        if not task or not date_str:
            flash('Todos los campos son obligatorios.', 'add_error')
            return redirect(url_for('add_appointment'))

        try:
            appointment_date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
            if appointment_date < datetime.date.today():
                flash('No se pueden programar citas en el pasado.', 'add_error')
                return redirect(url_for('add_appointment'))

            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("INSERT INTO appointments (user_id, task, date, status) VALUES (%s, %s, %s, %s)",
                           (session['id'], task, appointment_date, status))
            conn.commit()
            flash('Cita agregada con éxito.')
            return redirect(url_for('appointments'))
        except ValueError:
            flash('Formato de fecha inválido.', 'add_error')
            return redirect(url_for('add_appointment'))
        finally:
            cursor.close()
            conn.close()

    return render_template('add_appointment.html')

# --- Lógica para Editar Cita ---
@app.route('/edit_appointment/<int:id>', methods=['GET', 'POST'])
def edit_appointment(id):
    if 'loggedin' not in session:
        return redirect(url_for('index'))

    conn = get_db_connection()
    cursor = conn.cursor(MySQLdb.cursors.DictCursor)
    cursor.execute("SELECT * FROM appointments WHERE id = %s AND user_id = %s", (id, session['id']))
    appointment = cursor.fetchone()

    if not appointment or appointment['status'] != 'Pending':
        flash('No tienes permiso para editar esta cita o ya no está pendiente.')
        return redirect(url_for('appointments'))

    if request.method == 'POST':
        task = request.form['task']
        date_str = request.form['date']
        status = request.form['status']
        
        if not task or not date_str or not status:
            flash('Todos los campos son obligatorios.', 'edit_error')
            return redirect(url_for('edit_appointment', id=id))

        try:
            appointment_date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
            if appointment_date < datetime.date.today():
                flash('No se puede cambiar la fecha a una anterior.', 'edit_error')
                return redirect(url_for('edit_appointment', id=id))

            cursor.execute("UPDATE appointments SET task = %s, date = %s, status = %s WHERE id = %s", 
                           (task, appointment_date, status, id))
            conn.commit()
            flash('Cita actualizada con éxito.')
            return redirect(url_for('appointments'))
        except ValueError:
            flash('Formato de fecha inválido.', 'edit_error')
            return redirect(url_for('edit_appointment', id=id))
        finally:
            cursor.close()
            conn.close()
            
    cursor.close()
    conn.close()
    return render_template('edit_appointment.html', appointment=appointment)

# --- Lógica para Eliminar Cita ---
@app.route('/delete_appointment/<int:id>', methods=['POST'])
def delete_appointment(id):
    if 'loggedin' not in session:
        return redirect(url_for('index'))
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT status FROM appointments WHERE id = %s AND user_id = %s", (id, session['id']))
    appointment_status = cursor.fetchone()

    if appointment_status and appointment_status[0] == 'Pending':
        cursor.execute("DELETE FROM appointments WHERE id = %s AND user_id = %s", (id, session['id']))
        conn.commit()
        flash('Cita eliminada con éxito.')
    else:
        flash('No se puede eliminar esta cita.')
    
    cursor.close()
    conn.close()
    return redirect(url_for('appointments'))

if __name__ == '__main__':
    app.run(debug=True)
