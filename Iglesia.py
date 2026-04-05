import streamlit as st
import sqlite3
import pandas as pd
from datetime import datetime

# Configuración de la base de datos
def crear_db():
    conn = sqlite3.connect('datos_irc.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS miembros 
                 (nombre TEXT, apellido TEXT, edad INTEGER, dpi TEXT, 
                  direccion TEXT, telefono TEXT, estatus TEXT, ministerio TEXT, fecha_nac TEXT)''')
    conn.commit()
    conn.close()

crear_db()

# --- TÍTULOS PERSONALIZADOS ---
st.set_page_config(page_title="IRC - Registro", page_icon="⛪")
st.title("⛪ Datos de Iglesia Restauración Cristiana (IRC)")
st.subheader("Sistema de Gestión de Miembros")

# Formulario de entrada
with st.form("registro_irc"):
    st.write("### Ingrese los datos del miembro:")
    col1, col2 = st.columns(2)
    with col1:
        nom = st.text_input("Nombre")
        ape = st.text_input("Apellido")
        f_nac = st.date_input("Fecha de Nacimiento", min_value=datetime(1920, 1, 1))
        dp = st.text_input("DPI")
    with col2:
        dir = st.text_input("Dirección")
        tel = st.text_input("Teléfono")
        est = st.selectbox("Estatus", ["Activo", "Inactivo", "Visitante", "Miembro en prueba"])
        minis = st.text_input("Ministerio / Área a la que pertenece")
    
    boton = st.form_submit_button("Guardar en la Base de Datos")

if boton:
    if nom == "" or ape == "":
        st.error("Por favor, ingrese al menos el nombre y apellido.")
    else:
        conn = sqlite3.connect('datos_irc.db')
        c = conn.cursor()
        c.execute("INSERT INTO miembros VALUES (?,?,?,?,?,?,?,?,?)", 
                  (nom, ape, 0, dp, dir, tel, est, minis, str(f_nac)))
        conn.commit()
        conn.close()
        st.success(f"✅ Registro de {nom} {ape} guardado correctamente en IRC.")

# Sección para ver los datos guardados
st.divider()
if st.checkbox("🔍 Mostrar lista de miembros registrados en IRC"):
    conn = sqlite3.connect('datos_irc.db')
    df = pd.read_sql_query("SELECT * FROM miembros", conn)
    conn.close()
    if not df.empty:
        st.dataframe(df, use_container_width=True)
    else:
        st.info("Aún no hay registros en la base de datos.")