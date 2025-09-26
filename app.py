from fastapi import FastAPI
from fastapi.responses import HTMLResponse
import sqlite3

app = FastAPI()

def get_patient_from_db(patient_id: str):
    conn = sqlite3.connect("patients.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM patients WHERE patient_id=?", (patient_id,))
    row = cursor.fetchone()
    conn.close()
    return row

@app.get("/patient/{patient_id}", response_class=HTMLResponse)
def get_patient(patient_id: str):
    patient = get_patient_from_db(patient_id)
    if not patient:
        return "<h2>Patient not found</h2>"

    return f"""
    <h2>Patient Details</h2>
    <p><b>ID:</b> {patient[0]}</p>
    <p><b>Name:</b> {patient[1]}</p>
    <p><b>Age:</b> {patient[2]}</p>
    <p><b>Gender:</b> {patient[3]}</p>
    <p><b>Blood Group:</b> {patient[4]}</p>
    """
