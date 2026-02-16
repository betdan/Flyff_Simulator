import smtplib
from email.message import EmailMessage
from io import BytesIO
import pyautogui
from PIL import Image

def enviar_correo(remitente, password, destinatario, asunto, cuerpo):
    try:
        # --- Capturar pantalla ---
        captura = pyautogui.screenshot()       # Captura PIL.Image
        buffer = BytesIO()
        captura.save(buffer, format="PNG")     # Guardar en memoria
        buffer.seek(0)                         

        # Crear el mensaje
        mensaje = EmailMessage()
        mensaje["From"] = remitente
        mensaje["To"] = destinatario
        mensaje["Subject"] = asunto
        mensaje.set_content(cuerpo)

        mensaje.add_attachment(
            buffer.read(),
            maintype="image",
            subtype="png",
            filename="captura.png"
        )

        with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
            smtp.starttls()
            smtp.login(remitente, password)
            smtp.send_message(mensaje)

        print("Correo enviado correctamente")

    except Exception as e:
        print(f"Error al enviar el correo: {e}")


# ===== Ejemplo de uso =====
if __name__ == "__main__":
    enviar_correo(
        remitente="tucorreo@gmail.com",
        password="TU_CONTRASEÑA_DE_APLICACIÓN",
        destinatario="destino@correo.com",
        asunto="Prueba desde Python",
        cuerpo="Hola 👋, este es un correo enviado desde Python usando Gmail."
    )
