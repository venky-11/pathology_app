import qrcode

def generate_qr(patient_id):
    url = f"http://127.0.0.1:8000/patient/{patient_id}"  # change later to your domain
    img = qrcode.make(url)
    img.save(f"card_qr_{patient_id}.png")
    print(f"QR generated for patient {patient_id}")

# Example
generate_qr("12345")
generate_qr("67890")
