import streamlit as st
import requests
import pandas as pd

# --- CONFIGURACIÓN DE PÁGINA ---
st.set_page_config(
    page_title="VetCare Pro — Gerencia",
    page_icon="🐾",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# --- ESTILO VISUAL BLANCO Y MORADO PROFESIONAL (CSS) ---
st.markdown("""
    <style>
        /* Fondo general blanco/lavanda muy suave */
        .stApp {
            background-color: #F8F7FC;
            color: #4C1D95;
            font-family: 'Segoe UI', system-ui, -apple-system, sans-serif;
        }
        /* Forzar texto principal y etiquetas a morado */
        h1, h2, h3, h4, p, span, label, div[data-testid="stMarkdownContainer"] {
            color: #4C1D95 !important;
        }
        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 3rem;
            max-width: 1250px;
        }
        /* Banner Hero con imagen de perros y degradado morado */
        .hero-banner {
            background: linear-gradient(95deg, rgba(76, 29, 149, 0.90) 0%, rgba(124, 58, 237, 0.72) 100%),
                        url("https://images.unsplash.com/photo-1548199973-03cce0bbc87b?auto=format&fit=crop&w=1400&q=80");
            background-size: cover;
            background-position: center 40%;
            padding: 2.3rem 2.6rem;
            border-radius: 18px;
            margin-bottom: 1.5rem;
            box-shadow: 0 10px 28px rgba(109, 40, 217, 0.18);
        }
        .hero-title {
            color: #FFFFFF !important;
            font-size: 2.15rem;
            font-weight: 800;
            margin: 0;
            letter-spacing: -0.5px;
        }
        .hero-sub {
            color: #F3E8FF !important;
            font-size: 1rem;
            margin-top: 0.45rem;
            max-width: 680px;
        }
        /* Tarjetas KPI */
        div[data-testid="stMetric"] {
            background-color: #FFFFFF;
            border: 1px solid #E9D5FF;
            border-left: 5px solid #7C3AED;
            border-radius: 14px;
            padding: 1.2rem 1.4rem;
            box-shadow: 0 4px 14px rgba(109, 40, 217, 0.06);
        }
        div[data-testid="stMetricLabel"] p {
            color: #6D28D9 !important;
            font-weight: 700;
            font-size: 0.85rem;
            text-transform: uppercase;
            letter-spacing: 0.4px;
        }
        div[data-testid="stMetricValue"] div {
            color: #4C1D95 !important;
            font-weight: 800;
            font-size: 1.9rem;
        }
        /* Tarjetas de contenedores con borde nativo */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #FFFFFF !important;
            border: 1px solid #E9D5FF !important;
            border-radius: 16px !important;
            padding: 0.6rem 0.8rem !important;
            box-shadow: 0 4px 14px rgba(109, 40, 217, 0.05) !important;
        }
        /* Botones */
        .stButton > button {
            background-color: #7C3AED;
            color: #FFFFFF !important;
            border-radius: 10px;
            border: none;
            padding: 0.6rem 1.3rem;
            font-weight: 600;
            box-shadow: 0 3px 10px rgba(124, 58, 237, 0.25);
        }
        .stButton > button p {
            color: #FFFFFF !important;
        }
        .stButton > button:hover {
            background-color: #6D28D9;
            color: #FFFFFF !important;
        }
        /* Pestañas (Tabs) */
        .stTabs [data-baseweb="tab-list"] {
            gap: 10px;
            margin-bottom: 0.8rem;
            border-bottom: 2px solid #E9D5FF;
            padding-bottom: 0.4rem;
        }
        .stTabs [data-baseweb="tab"] {
            background-color: #FFFFFF;
            border: 1px solid #E9D5FF;
            border-radius: 10px;
            padding: 0.55rem 1.3rem;
            font-weight: 600;
        }
        .stTabs [data-baseweb="tab"] p {
            color: #6D28D9 !important;
        }
        .stTabs [aria-selected="true"] {
            background-color: #7C3AED !important;
            border-color: #7C3AED !important;
        }
        .stTabs [aria-selected="true"] p {
            color: #FFFFFF !important;
        }
        /* Campo de búsqueda */
        div[data-testid="stTextInput"] input {
            background-color: #FAF5FF !important;
            color: #4C1D95 !important;
            border: 1px solid #D8B4FE !important;
            border-radius: 10px !important;
        }
        /* Tarjeta de perro */
        .pet-card {
            border-radius: 16px;
            overflow: hidden;
            border: 1px solid #E9D5FF;
            background: #FFFFFF;
            box-shadow: 0 4px 14px rgba(109, 40, 217, 0.06);
        }
        .pet-card img {
            width: 100%;
            height: 175px;
            object-fit: cover;
        }
        .pet-card-body {
            padding: 1rem 1.2rem;
        }
    </style>
""", unsafe_allow_html=True)

SUPABASE_URL = "https://qtxcuvpjvlunzckoatos.supabase.co"
SUPABASE_KEY = "sb_publishable_o8WYb_xBUZbLb1cDbF2kVQ_rdPsGtIJ"

HEADERS = {
    "apikey": SUPABASE_KEY,
    "Authorization": f"Bearer {SUPABASE_KEY}",
    "Content-Type": "application/json"
}


def obtener_datos(tabla):
    try:
        url = f"{SUPABASE_URL}/rest/v1/{tabla}?select=*"
        response = requests.get(url, headers=HEADERS, timeout=10)
        if response.status_code == 200:
            return pd.DataFrame(response.json())
    except Exception as e:
        st.error(f"Error al conectar con la nube para {tabla}: {e}")
    return pd.DataFrame()


# --- BANNER HERO ---
st.markdown("""
    <div class="hero-banner">
        <p class="hero-title">🐾 VetCare Pro — Panel de Gerencia</p>
        <p class="hero-sub">Control integral de pagos por Yape, vacunas, dosis e inventario en tiempo real desde la nube.</p>
    </div>
""", unsafe_allow_html=True)

col_info, col_btn = st.columns([4, 1], vertical_alignment="center")
with col_info:
    st.caption("🟣 Conectado a la base de datos en la nube (**DatosTiabaya**)")
with col_btn:
    if st.button("🔄 Actualizar Datos", width="stretch"):
        st.rerun()

# --- CARGAR TABLAS DESDE SUPABASE ---
df_yape = obtener_datos("yape_pagos")
df_vacunas = obtener_datos("vacunas")
df_historial = obtener_datos("historial")
df_inventario = obtener_datos("inventario")

# --- CÁLCULOS ---
total_yape = float(df_yape["monto"].sum()) if not df_yape.empty and "monto" in df_yape.columns else 0.0
total_vacunas = float(df_vacunas["monto"].sum()) if not df_vacunas.empty and "monto" in df_vacunas.columns else 0.0
total_dosis = float(df_historial["ingreso"].sum()) if not df_historial.empty and "ingreso" in df_historial.columns else 0.0
ingresos_totales = total_yape + total_vacunas + total_dosis

cant_yape = len(df_yape) if not df_yape.empty else 0
cant_vacunas = len(df_vacunas) if not df_vacunas.empty else 0
cant_inv = len(df_inventario) if not df_inventario.empty else 0

# --- TARJETAS KPI ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("📱 Total Yapes", f"S/ {total_yape:,.2f}", f"{cant_yape} pagos")
col2.metric("🐾 Ingresos Vacunas", f"S/ {total_vacunas:,.2f}", f"{cant_vacunas} vacunas")
col3.metric("💉 Ingresos Dosis", f"S/ {total_dosis:,.2f}")
col4.metric("💰 Ingresos Totales", f"S/ {ingresos_totales:,.2f}")

st.write("")

# --- GRÁFICO + RESUMEN DEL DÍA ---
col_g1, col_g2 = st.columns([3, 2], gap="medium")

with col_g1:
    with st.container(border=True):
        st.subheader("📊 Comparativa de Ingresos por Tipo")
        st.caption("Visualiza cuánto ingresa por Yape, Vacunas y Dosis aplicadas.")
        df_resumen = pd.DataFrame({
            "Categoría": ["Yape", "Vacunas", "Dosis"],
            "Monto (S/)": [total_yape, total_vacunas, total_dosis]
        }).set_index("Categoría")
        st.bar_chart(df_resumen, color="#7C3AED", height=240, width="stretch")

with col_g2:
    st.markdown(f"""
        <div class="pet-card">
            <img src="https://images.unsplash.com/photo-1583511655857-d19b40a7a54e?auto=format&fit=crop&w=800&q=80" alt="Cuidado Veterinario">
            <div class="pet-card-body">
                <div style="font-weight:800; font-size:1.1rem; color:#4C1D95;">Resumen del día</div>
                <div style="color:#6D28D9; font-size:0.92rem; margin-top:6px; line-height:1.6;">
                    • <b>Yapes registrados:</b> {cant_yape}<br>
                    • <b>Vacunas aplicadas:</b> {cant_vacunas}<br>
                    • <b>Medicamentos en catálogo:</b> {cant_inv}
                </div>
            </div>
        </div>
    """, unsafe_allow_html=True)

st.write("")

# --- PESTAÑAS CON CONTENEDORES NATIVOS (SIN CAJAS VACÍAS) ---
tab_yape, tab_vacunas, tab_inventario = st.tabs([
    "📱 Pagos por Yape",
    "🐾 Control de Vacunación",
    "📦 Inventario en Veterinaria"
])

with tab_yape:
    with st.container(border=True):
        st.subheader("Pagos por Yape Recibidos")
        if not df_yape.empty:
            buscar_yape = st.text_input("🔍 Buscar por remitente o concepto:", placeholder="Ej: gerald, rops...", key="b_yape")
            df_yape_view = df_yape.copy()
            if buscar_yape:
                mask = df_yape_view.astype(str).apply(lambda x: x.str.contains(buscar_yape, case=False, na=False)).any(axis=1)
                df_yape_view = df_yape_view[mask]

            cols = [c for c in ["fecha_yape", "remitente", "concepto", "monto"] if c in df_yape_view.columns]
            st.dataframe(df_yape_view[cols], width="stretch", hide_index=True)

            if "concepto" in df_yape.columns and "monto" in df_yape.columns:
                st.markdown("**Desglose de pagos Yape por concepto:**")
                df_concepto = df_yape.groupby("concepto")["monto"].sum().reset_index().set_index("concepto")
                st.bar_chart(df_concepto, color="#9333EA", height=220, width="stretch")
        else:
            st.info("No hay registros de Yape en la nube todavía.")

with tab_vacunas:
    with st.container(border=True):
        st.subheader("Control de Vacunación")
        if not df_vacunas.empty:
            cols = [c for c in ["fecha", "paciente", "especie", "vacuna", "monto"] if c in df_vacunas.columns]
            st.dataframe(df_vacunas[cols], width="stretch", hide_index=True)

            if "vacuna" in df_vacunas.columns and "monto" in df_vacunas.columns:
                st.markdown("**Ingresos por tipo de vacuna:**")
                df_vac_chart = df_vacunas.groupby("vacuna")["monto"].sum().reset_index().set_index("vacuna")
                st.bar_chart(df_vac_chart, color="#7C3AED", height=220, width="stretch")
        else:
            st.info("No hay vacunas registradas en la nube todavía.")

with tab_inventario:
    with st.container(border=True):
        st.subheader("Estado del Inventario en la Veterinaria")
        if not df_inventario.empty:
            cols = [c for c in ["nombre", "proveedor", "ml_totales", "cap_frasco", "venta_ml"] if c in df_inventario.columns]
            st.dataframe(df_inventario[cols], width="stretch", hide_index=True)
        else:
            st.info("No hay inventario sincronizado.")