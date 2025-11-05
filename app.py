from flask import Flask, render_template, request, redirect, url_for, session
from datetime import timedelta

app = Flask(__name__)
app.secret_key = "clave_secreta_segura"
app.permanent_session_lifetime = timedelta(minutes=5)

USUARIO_CORRECTO = "admin"
PASSWORD_CORRECTA = "1234"

@app.route('/')
def index():
    session.permanent = True
    session['intentos'] = 0
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    usuario = request.form['usuario'].lower()
    password = request.form['password']

    if 'intentos' not in session:
        session['intentos'] = 0

    if usuario == USUARIO_CORRECTO.lower() and password == PASSWORD_CORRECTA:
        session.pop('intentos', None)
        return "<h2 style='text-align:center; margin-top:50px;'>✅ Bienvenido, acceso concedido.</h2>"

    session['intentos'] += 1

    if session['intentos'] >= 3:
        session.pop('intentos', None)
        return render_template('error.html')

    return render_template('index.html', error=f"❌ Usuario o contraseña incorrectos. Intento {session['intentos']} de 3.")

@app.errorhandler(404)
def page_not_found(e):
    return render_template('error.html'), 404

if __name__ == '__main__':
    app.run(debug=True)
