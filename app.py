import streamlit as st
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

def enviar_correo(tipo_problema, prioridad, descripcion):
    remitente = st.secrets["EMAIL_SENDER"]
    password = st.secrets["EMAIL_PASSWORD"]
    destinatario = st.secrets["EMAIL_RECEIVER"]

    msg = MIMEMultipart()
    msg['From'] = remitente
    msg['To'] = destinatario
    msg['Subject'] = f"Nuevo reporte: {tipo_problema} (Prioridad: {prioridad})"
    
    cuerpo = f"Tipo de problema: {tipo_problema}\nPrioridad: {prioridad}\nDescripción de la incidencia:\n{descripcion}\n\n*Nota: Este reporte no ha sido almacenado en ninguna base de datos.*"
    msg.attach(MIMEText(cuerpo, 'plain'))
    
    try:
        server = smtplib.SMTP('smtp.gmail.com', 587)
        server.starttls()
        server.login(remitente, password)
        server.send_message(msg)
        server.quit()
        return True
    except Exception as e:
        st.error(f"Error: {e}")
        return False

st.title("Soporte Técnico en la Nube ☁️")
st.write("Complete el formulario para reportar una incidencia.")

with st.form("formulario_reporte"):
    tipo_problema = st.selectbox("Tipo de problema", ["Hardware", "Software", "Redes", "Accesos", "Otro"])
    prioridad = st.selectbox("Prioridad", ["Baja", "Media", "Alta", "Urgente"])
    descripcion = st.text_area("Descripción del problema")
    
    if st.form_submit_button("ENVIAR REPORTE"):
        if descripcion.strip():
            with st.spinner("Enviando reporte..."):
                if enviar_correo(tipo_problema, prioridad, descripcion):
                    st.success("¡Reporte enviado correctamente! Su reporte ha sido enviado al administrador.")
        else:
            st.warning("⚠️ La descripción del problema es obligatoria.")
