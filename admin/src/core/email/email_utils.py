from flask import current_app
from flask_mail import Message, Mail
from datetime import datetime
import uuid
mail = None

def init_app(app):
    """"Configurar variable para enviar mails"""
    app.config['MAIL_SERVER'] = 'smtp.gmail.com'
    app.config['MAIL_PORT'] = 587
    app.config['MAIL_USE_TLS'] = True
    app.config['MAIL_USE_SSL'] = False

    global mail
    mail = Mail(app)

def send_confirmation_email(email : str):
    """"Envio de Mail de confirmacion"""
    try:
        token = str(uuid.uuid4())
        final_url = current_app.config["ADMIN_URL"] + "/auth/confirmemail?token=" + token
        message = Message("Mail de confirmacion para tu cuenta de CIDEPINT", recipients=[email])
        message.body = "Hola! Para terminar el registro, debes confirmar tu cuenta de CIDEPINT Clickea en el siguiente link para terminar el proceso: " + final_url
        message.sender = ("Grupo CIDEPINT", current_app.config["MAIL_USERNAME"])
        mail.send(message)
        return token
    except Exception:
        return False

def send_email(subject : str, recipients : list, body : str):
    """"Envio de Mail"""
    message = Message(subject, recipients=recipients)
    message.body = body
    message.sender = ("Grupo CIDEPINT", current_app.config["MAIL_USERNAME"])
    try:
        mail.send(message)
        return True
    except Exception:
        return False
