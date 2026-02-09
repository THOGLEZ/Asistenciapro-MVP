import streamlit as st
import pandas as pd
import time

# Configuración de la página
st.set_page_config(page_title="Asistencia Pro - Panel de Control", layout="centered")

st.title("🚀 Asistencia Pro SpA")
st.subheader("Plataforma de Gestión Automotriz")

# Menú lateral para simular los Perfiles
perfil = st.sidebar.selectbox("Selecciona Perfil", ["Cliente (Auxilio)", "Mecánico (Trabajador)", "Administrador (SpA)"])

if perfil == "Cliente (Auxilio)":
    st.write("### 🚨 ¿Necesitas ayuda?")
    problema = st.selectbox("¿Qué le pasó a tu auto?", ["No enciende", "Pinchazo de neumático", "Batería muerta", "Falla eléctrica (EV)", "Otro"])
    
    if st.button("Solicitar Asistencia Ahora"):
        with st.spinner('Buscando mecánico más cercano...'):
            time.sleep(2) # Simulación de búsqueda
        st.success("✅ Mecánico encontrado: Juan Pérez (a 1.5 km de distancia)")
        st.info("📍 Ubicación compartida: San Joaquín, Santiago.")
        st.map() # Esto muestra un mapa (requiere datos de GPS reales, aquí se ve por defecto)

elif perfil == "Mecánico (Trabajador)":
    st.write("### 🛠 Panel del Mecánico")
    st.metric(label="Ganancias de la semana", value="$145.000", delta="+12%")
    
    st.write("#### Solicitudes Pendientes")
    data = {
        'Cliente': ['Ignacio', 'Catalina'],
        'Falla': ['Batería', 'Motor Eléctrico'],
        'Distancia': ['2.1 km', '0.5 km']
    }
    st.table(pd.DataFrame(data))
    
    if st.button("Aceptar Servicio más cercano"):
        st.warning("⚠️ Ruta trazada hacia el cliente. ¡En marcha!")

elif perfil == "Administrador (SpA)":
    st.write("### 📈 Reporte de Negocio")
    col1, col2 = st.columns(2)
    col1.metric("Total Suscriptores", "124")
    col2.metric("Comisiones SpA", "$380.000", delta="$45.000 esta semana")
    
    st.write("#### Estado de la Flota")
    st.bar_chart({"Servicios": [5, 12, 3, 8, 15]}) # Simulación de servicios por día
