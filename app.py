import streamlit as st
import pandas as pd
from datetime import datetime
from PIL import Image
import io

# CONFIGURACIÓN GENERAL
st.set_page_config(
    page_title="Registro de Charlas - ISO + D.S. 050-2014-TR",
    layout="wide"
)

# ======= CABECERA DEL FORMATO =========
col_logo, col_title, col_info = st.columns([1, 5, 2])

with col_logo:
    try:
        logo = Image.open("images.png")
        st.image(logo, width=120)
    except:
        st.write("**[LOGO]**")

with col_title:
    st.markdown("""
    <h2 style="text-align:center; margin-bottom:0px;">
    FORMATO: REGISTRO DE ASISTENCIA – CHARLA DE 5 MINUTOS
    </h2>
    <h5 style="text-align:center; color:#444;">
    Cumple ISO 9001 / ISO 14001 / ISO 45001 y D.S. 050-2014-TR
    </h5>
    """, unsafe_allow_html=True)

with col_info:
    st.write("**CÓDIGO:** F-RH-004-02")
    st.write("**VERSIÓN:** V.03")
    st.write("**APROBADO:** 14/02/2020")
    st.write("**PÁGINA:** 1 de 1")

st.markdown("---")

# ========== DATOS GENERALES ==========
st.subheader("📝 Datos Generales de la Charla")

col1, col2, col3 = st.columns(3)

with col1:
    razon = st.text_input("Razón Social")
    domicilio = st.text_input("Domicilio")
    horario = st.text_input("Horario")

with col2:
    ruc = st.text_input("RUC")
    actividad = st.text_input("Actividad Económica")
    capacitador = st.text_input("Capacitador o Entrenador")

with col3:
    trabajadores = st.number_input("N° Trabajadores", min_value=1)
    fecha = st.date_input("Fecha", datetime.now())
    horas = st.text_input("N° de Horas")

tema = st.text_input("Tema de la Charla")

st.markdown("---")

# ========== CAMPOS EXIGIDOS POR EL D.S. 050-2014-TR ==========
st.subheader("⚠ Requisitos Exigidos por el D.S. 050-2014-TR")

tipo_cap = st.selectbox(
    "Tipo de Capacitación",
    [
        "Inducción General (050-2014-TR)",
        "Inducción Específica",
        "Capacitación por Riesgo",
        "Entrenamiento Operativo",
        "Simulacro de Emergencia",
        "Refuerzo / Actualización",
        "Otro"
    ]
)

objetivo = st.text_input("Objetivo de la Charla (Conforme 050-2014-TR)")
riesgo = st.text_input("Riesgo Asociado al Tema")

st.markdown("---")

# ========== REGISTRO DE ASISTENTES ==========
st.subheader("🧍 Lista de Asistentes (Máx. 20)")

df_base = pd.DataFrame({
    "Nombre Completo": ["" for _ in range(20)],
    "DNI": ["" for _ in range(20)],
    "Área": ["" for _ in range(20)],
    "Observación": ["" for _ in range(20)],
})

df = st.data_editor(
    df_base,
    num_rows="dynamic",
    use_container_width=True,
    key="tabla_asistentes"
)

st.markdown("---")

# ========== GUARDAR REGISTRO ==========
if st.button("💾 Guardar Registro Final"):
    df_final = df.copy()

    df_final["Razón Social"] = razon
    df_final["RUC"] = ruc
    df_final["Domicilio"] = domicilio
    df_final["Actividad Económica"] = actividad
    df_final["N° Trabajadores"] = trabajadores
    df_final["Tema"] = tema
    df_final["Fecha"] = fecha.strftime("%d/%m/%Y")
    df_final["Capacitador"] = capacitador
    df_final["N° Horas"] = horas
    df_final["Horario"] = horario
    df_final["Tipo Capacitación (050)"] = tipo_cap
    df_final["Objetivo (050)"] = objetivo
    df_final["Riesgo Asociado"] = riesgo
    df_final["Fecha Registro"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # Exportar a Excel en memoria
    output = io.BytesIO()
    df_final.to_excel(output, index=False)
    output.seek(0)

    st.download_button(
        label="📥 Descargar Registro en Excel",
        data=output,
        file_name=f"registro_charla_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

    st.success("Registro generado correctamente ✔")
