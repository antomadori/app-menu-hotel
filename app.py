import streamlit as st
import pandas as pd
from datetime import datetime

# --- CONFIGURACIÓN DE LA PÁGINA ---
st.set_page_config(page_title="Menú Semanal Hotel", layout="centered")

# --- MEMORIA TEMPORAL (SESSION STATE) ---
# Esto sirve para que la app recuerde los datos mientras está abierta
if 'menu_semanal' not in st.session_state:
    st.session_state['menu_semanal'] = {
        "Lunes": ["Milanesa con puré", "Ensalada César", "Tarta de verdura"],
        "Martes": ["Pollo al horno", "Fideos con tuco", "Ensalada mixta"],
        "Miércoles": ["Carne a la olla", "Arroz primavera", "Tortilla de papa"],
        "Jueves": ["Pastel de carne", "Wok de vegetales", "Pizzetas"],
        "Viernes": ["Empanadas", "Hamburguesa completa", "Ensalada de frutas"]
    }

if 'pedidos' not in st.session_state:
    st.session_state['pedidos'] = []

# --- TÍTULO ---
st.title("🍽️ Gestión de Menú Semanal")

# --- CREAMOS PESTAÑAS ---
tab1, tab2 = st.tabs(["📝 Hacer Pedido (Para Todos)", "⚙️ Admin (Para Ella)"])

# --- PESTAÑA 1: USUARIOS (HACER PEDIDO) ---
with tab1:
    st.header("Realiza tu pedido")
    
    with st.form("form_pedido"):
        nombre = st.text_input("Tu Nombre y Apellido")
        
        col1, col2 = st.columns(2)
        with col1:
            opcion_lunes = st.selectbox("Lunes", ["-"] + st.session_state['menu_semanal']["Lunes"])
            opcion_martes = st.selectbox("Martes", ["-"] + st.session_state['menu_semanal']["Martes"])
            opcion_miercoles = st.selectbox("Miércoles", ["-"] + st.session_state['menu_semanal']["Miércoles"])
        with col2:
            opcion_jueves = st.selectbox("Jueves", ["-"] + st.session_state['menu_semanal']["Jueves"])
            opcion_viernes = st.selectbox("Viernes", ["-"] + st.session_state['menu_semanal']["Viernes"])
            
        comentarios = st.text_area("Aclaraciones (ej: Sin sal, soy celíaco)")
        
        enviar = st.form_submit_button("Confirmar Pedido")
        
        if enviar:
            if nombre:
                # Guardamos el pedido en la memoria temporal
                nuevo_pedido = {
                    "Nombre": nombre,
                    "Lunes": opcion_lunes,
                    "Martes": opcion_martes,
                    "Miércoles": opcion_miercoles,
                    "Jueves": opcion_jueves,
                    "Viernes": opcion_viernes,
                    "Comentarios": comentarios,
                    "Fecha": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                }
                st.session_state['pedidos'].append(nuevo_pedido)
                st.success(f"¡Gracias {nombre}! Tu pedido ha sido registrado.")
            else:
                st.error("Por favor, escribe tu nombre.")

# --- PESTAÑA 2: ADMIN (VER Y DESCARGAR) ---
with tab2:
    st.info("Área exclusiva para la administración del menú.")
    
    # 1. Ver pedidos actuales
    st.subheader("📋 Pedidos Recibidos")
    if len(st.session_state['pedidos']) > 0:
        df = pd.DataFrame(st.session_state['pedidos'])
        st.dataframe(df)
        
        # Botón para descargar Excel
        # Nota: Usamos CSV por simplicidad y compatibilidad total
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button(
            label="📥 Descargar Pedidos en Excel (CSV)",
            data=csv,
            file_name='pedidos_semanales.csv',
            mime='text/csv',
        )
    else:
        st.write("Aún no hay pedidos cargados.")

    st.divider()

    # 2. Configurar el Menú (Simulación básica)
    st.subheader("✏️ Editar Opciones del Menú")
    dia_a_editar = st.selectbox("Elegir día para editar", ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes"])
    nuevo_plato = st.text_input(f"Agregar una opción nueva al {dia_a_editar}")
    
    if st.button("Agregar Plato"):
        if nuevo_plato:
            st.session_state['menu_semanal'][dia_a_editar].append(nuevo_plato)
            st.success(f"Agregado '{nuevo_plato}' al menú del {dia_a_editar}")