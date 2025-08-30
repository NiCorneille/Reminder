# app/routes.py
from flask import jsonify, render_template, request, redirect, url_for, session, flash
from .models import create_user, get_user_by_email, create_medication, get_medications_by_user, create_contact
import bcrypt

def init_routes(app):
    # Middleware pour vérifier si l'utilisateur est connecté
    def login_required(f):
        def wrapper(*args, **kwargs):
            if 'user_id' not in session:
                flash("Veuillez vous connecter pour accéder à cette page.", "error")
                return redirect(url_for('login'))
            return f(*args, **kwargs)
        wrapper.__name__ = f.__name__
        return wrapper

    @app.route('/')
    def index():
        return render_template('index.html')

    @app.route('/login', methods=['GET', 'POST'])
    def login():
        if request.method == 'POST':
            print("Formulaire soumis avec les données:", request.form)  # Log
            try:
                email = request.form['email']
                password = request.form['password']
                print(f"Tentative de connexion avec email: {email}")  # Log
                user = get_user_by_email(app, email)
                print(f"Utilisateur trouvé: {user}")  # Log
                if user:
                    print(f"Hash stocké: {user['password_hash']}")  # Log
                    print(f"Mot de passe saisi: {password}")  # Log
                    if bcrypt.checkpw(password.encode('utf-8'), user['password_hash'].encode('utf-8')):
                        print("Mot de passe correct !")  # Log
                        session['user_id'] = user['user_id']
                        session['email'] = user['email']  # Stocker l'email dans la session
                        flash("Connexion réussie !", "success")
                        return redirect(url_for('dashboard'))
                    else:
                        print("Mot de passe incorrect.")  # Log
                        flash("Email ou mot de passe incorrect.", "error")
                else:
                    print("Utilisateur non trouvé.")  # Log
                    flash("Email ou mot de passe incorrect.", "error")
            except KeyError as e:
                print(f"Erreur dans le formulaire: Clé manquante - {e}")  # Log
                flash(f"Erreur: Champ manquant dans le formulaire ({e}).", "error")
        return render_template('login.html')

    @app.route('/register', methods=['GET', 'POST'])
    def register():
        if request.method == 'POST':
            username = request.form.get('username', '')  # Username est optionnel
            email = request.form['email']
            password = request.form['password']
            password_hash = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
            print(f"Inscription - Email: {email}, Hash généré: {password_hash}")  # Log
            try:
                create_user(app, username, email, password_hash)
                flash("Inscription réussie ! Veuillez vous connecter.", "success")
                return redirect(url_for('login'))
            except Exception as e:
                flash(f"Erreur lors de l'inscription : {str(e)}", "error")
        return render_template('register.html')

    @app.route('/profile')
    @login_required
    def profile():
        user = get_user_by_email(app, session['email'])
        return render_template('profile.html', username=user['username'], email=user['email'])

    @app.route('/add_medication', methods=['GET', 'POST'])
    @login_required
    def add_medication():
        if request.method == 'POST':
            name = request.form['name']
            dosage = request.form['dosage']
            frequency = request.form['frequency']
            user_id = session['user_id']
            try:
                create_medication(app, user_id, name, dosage, frequency)
                flash("Médicament ajouté avec succès !", "success")
                return redirect(url_for('dashboard'))
            except Exception as e:
                flash(f"Erreur lors de l'ajout du médicament : {str(e)}", "error")
        return render_template('add_medication.html')

    @app.route('/dashboard')
    @login_required
    def dashboard():
        return render_template('dashboard.html')

    @app.route('/api/medications')
    @login_required
    def api_medications():
        user_id = session['user_id']
        medications = get_medications_by_user(app, user_id)
        return jsonify(medications)

    @app.route('/contact', methods=['GET', 'POST'])
    def contact():
        if request.method == 'POST':
            subject = request.form['subject']
            message = request.form['message']
            user_id = session.get('user_id')
            try:
                create_contact(app, user_id, subject, message)
                flash("Message envoyé avec succès !", "success")
                return redirect(url_for('index'))
            except Exception as e:
                flash(f"Erreur lors de l'envoi du message : {str(e)}", "error")
        return render_template('contact.html')

    @app.route('/logout')
    @login_required
    def logout():
        session.pop('user_id', None)
        session.pop('email', None)
        flash("Déconnexion réussie.", "success")
        return redirect(url_for('index'))

    @app.route('/test_db')
    def test_db():
        try:
            conn = app.config['get_db_connection']()
            cursor = conn.cursor()
            cursor.execute("SELECT 1")
            result = cursor.fetchone()
            cursor.close()
            conn.close()
            return jsonify({"status": "success", "message": "Database connected"})
        except Exception as e:
            return jsonify({"status": "error", "message": str(e)})