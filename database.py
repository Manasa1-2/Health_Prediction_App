import sqlite3

def create_table():
    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS patients(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT, dob TEXT, email TEXT, glucose TEXT,
        haemoglobin REAL, cholesterol REAL, remarks TEXT
    )
    """)
    conn.commit()
    conn.close()
def add_patient(name, dob, email, glucose, haemoglobin, cholesterol, remarks):
    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()
    cursor.execute("""
    INSERT INTO patients(
    name, dob, email, glucose, haemoglobin, cholesterol, remarks)
    VALUES(?, ?, ?, ?, ?, ?, ?)               
    """, (name, dob, email, glucose, haemoglobin, cholesterol, remarks))
    conn.commit()
    conn.close()
def view_patient():
    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients")
    data = cursor.fetchall()
    conn.close()
    return data
def update_patient(id, name, dob, email, glucose, haemoglobin, cholesterol, remarks):
    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()
    cursor.execute("""
    UPDATE patients
    SET name=?, 
        dob=?, 
        email=?, 
        glucose=?, 
        haemoglobin=?, 
        cholesterol=?, 
        remarks=? 
    WHERE id=?          
    """, (name, dob, email, glucose, haemoglobin, cholesterol, remarks, id))
    conn.commit()
    conn.close()
def delete_patient(id):
    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()
    cursor.execute("DELETE FROM patients WHERE id=?", (id,))
    conn.commit()
    conn.close()