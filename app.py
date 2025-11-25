from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import datetime

app = Flask(__name__)
usuarios = {}

def generar_codigo(tipo):
    fecha = datetime.datetime.now().strftime("%Y%m%d%H%M")
    return f"EA-{tipo}-{fecha}"

@app.route('/whatsapp', methods=['POST'])
def whatsapp_bot():
    numero = request.form.get('From')
    mensaje = request.form.get('Body').strip().lower()

    if numero not in usuarios:
        usuarios[numero] = {"estado": "inicio"}

    respuesta = MessagingResponse()
    msg = respuesta.message()
    estado = usuarios[numero]["estado"]

    if estado == "inicio":
        msg.body(
            "🌿 *Línea de Atención de Emergencias Ambientales – DAGMA Cali*\n"
            "Selecciona el tipo de emergencia:\n"
            "1️⃣ Árbol caído o en riesgo\n"
            "2️⃣ Fauna silvestre\n"
            "3️⃣ Vertimiento / contaminación\n"
            "4️⃣ Incendio forestal\n"
            "5️⃣ Ruido / contaminación\n"
            "6️⃣ Otro caso\n"
        )
        usuarios[numero]["estado"] = "seleccion"
        return str(respuesta)

    if estado == "seleccion":
        categorias = {
            "1": "ARB", "2": "FAU", "3": "VER",
            "4": "INC", "5": "RUI", "6": "OTR"
        }
        if mensaje in categorias:
            usuarios[numero]["tipo"] = categorias[mensaje]
            usuarios[numero]["estado"] = "info"
            msg.body("📍 Envía la ubicación y fotos de la emergencia.")
        else:
            msg.body("Selecciona un número válido (1 al 6).")
        return str(respuesta)

    if estado == "info":
        tipo = usuarios[numero]["tipo"]
        codigo = generar_codigo(tipo)
        usuarios[numero]["estado"] = "inicio"

        msg.body(
            f"Gracias. Tu reporte se registró.\n"
            f"🚨 *Código:* {codigo}\n"
            "Un técnico del DAGMA atenderá el caso."
        )
        return str(respuesta)

    return str(respuesta)
