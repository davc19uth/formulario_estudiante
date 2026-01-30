# Milton Canales
# Formulario de Registro de Asignaturas usando Streamlit

import streamlit as st
import pandas as pd

# Función para agregar una nueva asignatura al DataFrame
def agregar_asignatura(nombre, codigo, fecha_registro, hora_inicio, hora_final, aula, maestro, campo_estudio):
    nueva_fila = {
        "Nombre": nombre,
        "Codigo": codigo,
        "Fecha Registro": fecha_registro,
        "Hora Inicio": hora_inicio,
        "Hora Final": hora_final,
        "Aula": aula,
        "Maestro": maestro,
        "Campo Estudio": campo_estudio
    }

    # Agregar la nueva fila al DataFrame en el estado de la sesión
    st.session_state.table_data = pd.concat(
        [st.session_state.table_data,
        pd.DataFrame([nueva_fila])],
        ignore_index = True
    )

# Inicializar el DataFrame en el estado de la sesión si no existe
if "table_data" not in st.session_state:
    st.session_state.table_data = pd.DataFrame(
        columns = ["Nombre", "Codigo", "Fecha Registro", "Hora Inicio", "Hora Final", "Aula", "Maestro", "Campo Estudio"]
    )

# Contador para forzar recreación del formulario (Limpiar campos)
st.session_state.setdefault("form_key", 0)

# Título centrado
st.write("<center><h1>Registro de Asignaturas Para Estudiantes</h1></center>", unsafe_allow_html=True)

# Botón para limpiar el formulario
if st.button("Nueva Registro"):
    st.session_state.table_data = pd.DataFrame(
        columns = ["Nombre", "Codigo", "Fecha Registro", "Hora Inicio", "Hora Final", "Aula", "Maestro", "Campo Estudio"]
    )
    
    # Resetear el contador del formulario
    st.session_state.form_key = 0
    st.rerun()

# Formulario de entrada de datos
with st.form("asignatura_form_" + str(st.session_state.form_key)):
    asignatura_nombre = st.text_input("Nombre de la Asignatura")
    asignatura_codigo = st.text_input("Codigo de la Asignatura")
    asignatura_fecha_registro = st.date_input("Fecha de Registro")
    asignatura_hora_inicio = st.time_input("Hora de Inicio")
    asignatura_hora_final = st.time_input("Hora Final")
    asignatura_aula = st.text_input("Aula")
    asignatura_maestro = st.text_input("Maestro")
    asignatura_campo_estudio = st.text_input("Campo de Estudio")

    # Botón para agregar la asignatura
    agregar_button = st.form_submit_button("Agregar Asignatura")

# Procesar el formulario al hacer clic en el botón
if agregar_button:
    agregar_asignatura(
        nombre = asignatura_nombre,
        codigo = asignatura_codigo,
        fecha_registro = asignatura_fecha_registro,
        hora_inicio = asignatura_hora_inicio,
        hora_final = asignatura_hora_final,
        aula = asignatura_aula,
        maestro = asignatura_maestro,
        campo_estudio = asignatura_campo_estudio
    )

    # Incrementar el contador para recrear el formulario
    st.session_state.form_key += 1
    st.rerun()

# Mostrar la tabla de asignaturas registradas
st.dataframe(
    st.session_state.table_data,
    column_config = {
        "Fecha Registro" : st.column_config.DateColumn("Fecha Registro", format = "DD/MM/YYYY"),
        "Hora Inicio" : st.column_config.TimeColumn("Hora Inicio", format = "HH:mm"),
        "Hora Final" : st.column_config.TimeColumn("Hora Final", format = "HH:mm"),
    }
)