# app/models.py
import mysql.connector

def create_user(app, username, email, password_hash):
    conn = app.config['get_db_connection']()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO users (username, email, password_hash) VALUES (%s, %s, %s)",
            (username, email, password_hash)
        )
        conn.commit()
    except mysql.connector.Error as e:
        raise e
    finally:
        cursor.close()
        conn.close()

def get_user_by_email(app, email):
    conn = app.config['get_db_connection']()
    cursor = conn.cursor(dictionary=True)
    try:
        print(f"Recherche de l'utilisateur par email: {email}")  # Log
        cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
        user = cursor.fetchone()
        print(f"Résultat de la requête: {user}")  # Log
        return user
    except mysql.connector.Error as e:
        print(f"Erreur SQL: {e}")  # Log
        raise e
    finally:
        cursor.close()
        conn.close()

def create_medication(app, user_id, name, dosage, frequency):
    conn = app.config['get_db_connection']()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO medications (user_id, name, dosage, frequency) VALUES (%s, %s, %s, %s)",
            (user_id, name, dosage, frequency)
        )
        conn.commit()
    except mysql.connector.Error as e:
        raise e
    finally:
        cursor.close()
        conn.close()

def get_medications_by_user(app, user_id):
    conn = app.config['get_db_connection']()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("SELECT * FROM medications WHERE user_id = %s", (user_id,))
        medications = cursor.fetchall()
        return medications
    except mysql.connector.Error as e:
        raise e
    finally:
        cursor.close()
        conn.close()

def create_contact(app, user_id, subject, message):
    conn = app.config['get_db_connection']()
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO contacts (user_id, subject, message) VALUES (%s, %s, %s)",
            (user_id, subject, message)
        )
        conn.commit()
    except mysql.connector.Error as e:
        raise e
    finally:
        cursor.close()
        conn.close()