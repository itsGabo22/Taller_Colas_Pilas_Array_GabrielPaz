__autor__ = "Gabriel Esteban Paz Guerrero"
__license__ = "GPL"
__version__ = "1.0.0"
__email__ = "gabriel.pazg@campusucc.edu.com"


import streamlit as st
from collections import deque
import pandas as pd

st.set_page_config(page_title="Amazon Hub", layout="centered")


st.markdown("""
<style>
    .stTabs [data-baseweb="tab"] { font-size: 1rem; font-weight: 600; }
</style>
""", unsafe_allow_html=True)

st.title("Amazon Hub — Centro de Distribución")
st.caption("Simulador de logística con Colas, Pilas y Arrays.")

# ─────────────────────────────────────────────
# ESTRUCTURAS DE DATOS
# ─────────────────────────────────────────────

# COLA (FIFO) — recepción de pedidos
if "queue" not in st.session_state:
    st.session_state.queue = deque()

# PILA (LIFO) — carga del camión
if "truck" not in st.session_state:
    st.session_state.truck = []

# ARRAY 2-D — estanterías del almacén (3 pasillos × 5 posiciones)
AISLES     = ["Electrónica", "Ropa", "Alimentos"]
POSITIONS  = 5
if "shelves" not in st.session_state:
    st.session_state.shelves = [["—"] * POSITIONS for _ in AISLES]

queue   = st.session_state.queue
truck   = st.session_state.truck
shelves = st.session_state.shelves

# ─────────────────────────────────────────────
# TABS de navegación
# ─────────────────────────────────────────────
tab1, tab2, tab3 = st.tabs(["📬 Cola de Pedidos", "🚛 Camión (Pila)", "🗄️ Inventario (Array)"])

# ══════════════════════════════
# TAB 1 – COLA FIFO
# ══════════════════════════════
with tab1:
    st.subheader("Cola de Recepción de Pedidos (FIFO)")
    st.caption("Los pedidos se atienden en orden de llegada: primero en entrar, primero en salir.")

    with st.form("form_queue", clear_on_submit=True):
        customer = st.text_input("Nombre del cliente")
        address  = st.text_input("Dirección de entrega")
        add_btn  = st.form_submit_button("➕ Agregar pedido")
        if add_btn:
            if customer and address:
                n = len(queue) + 1
                queue.append({"id": f"P-{n:03d}", "customer": customer, "address": address})
                st.success(f"Pedido P-{n:03d} agregado a la cola.")
            else:
                st.error("Completa todos los campos.")

    col_a, col_b = st.columns(2)
    with col_a:
        if st.button("Atender siguiente pedido", use_container_width=True):
            if queue:
                p = queue.popleft()
                st.success(f"Atendido: {p['id']} — {p['customer']} → {p['address']}")
            else:
                st.warning("La cola está vacía.")
    with col_b:
        st.metric("Pedidos en cola", len(queue))

    st.markdown("---")
    st.markdown("**Estado actual de la cola:**")
    if queue:
        for i, p in enumerate(queue):
            label = "**PRÓXIMO**" if i == 0 else f"#{i+1}"
            st.write(f"{label} — `{p['id']}` | {p['customer']} → {p['address']}")
    else:
        st.info("La cola está vacía.")

# ══════════════════════════════
# TAB 2 – PILA LIFO (CAMIÓN)
# ══════════════════════════════
with tab2:
    st.subheader("Carga del Camión (LIFO)")
    st.caption("El último paquete en entrar es el primero en salir. Optimiza la ruta de entrega.")

    with st.form("form_truck", clear_on_submit=True):
        package  = st.text_input("Descripción del paquete")
        load_btn = st.form_submit_button("📥 Cargar al camión")
        if load_btn:
            if package:
                truck.append(package)
                st.success(f"'{package}' cargado en el nivel {len(truck)}.")
            else:
                st.error("Escribe una descripción.")

    col_c, col_d = st.columns(2)
    with col_c:
        if st.button("Entregar paquete del tope", use_container_width=True):
            if truck:
                p = truck.pop()
                st.success(f"Entregado: '{p}'")
            else:
                st.warning("El camión está vacío.")
    with col_d:
        st.metric("Paquetes en camión", len(truck))

    st.markdown("---")
    st.markdown("**Pila del camión** (↑ tope = sale primero):")
    if truck:
        for i, p in enumerate(reversed(truck)):
            label = "**TOPE**" if i == 0 else f"  Nivel {len(truck) - i}"
            st.write(f"{label} — {p}")
    else:
        st.info("El camión está vacío.")

# ══════════════════════════════
# TAB 3 – ARRAY 2-D (INVENTARIO)
# ══════════════════════════════
with tab3:
    st.subheader("Inventario de Estanterías (Array 2-D)")
    st.caption(f"Array de {len(AISLES)} pasillos × {POSITIONS} posiciones físicas.")

    col_e, col_f = st.columns(2)
    with col_e:
        with st.form("form_add", clear_on_submit=True):
            st.markdown("**Agregar producto**")
            product = st.text_input("Nombre del producto")
            aisle_a = st.selectbox("Pasillo", range(len(AISLES)),
                                   format_func=lambda i: f"{i} — {AISLES[i]}", key="pa")
            pos_a   = st.selectbox("Posición", range(POSITIONS), key="poa")
            ok_add  = st.form_submit_button("Guardar")
            if ok_add:
                if product:
                    if shelves[aisle_a][pos_a] == "—":
                        shelves[aisle_a][pos_a] = product
                        st.success(f"'{product}' guardado en [{aisle_a}][{pos_a}].")
                    else:
                        st.error("Posición ya ocupada.")
                else:
                    st.error("Escribe el nombre del producto.")

    with col_f:
        with st.form("form_remove", clear_on_submit=True):
            st.markdown("**Retirar producto**")
            aisle_d = st.selectbox("Pasillo", range(len(AISLES)),
                                   format_func=lambda i: f"{i} — {AISLES[i]}", key="pd")
            pos_d   = st.selectbox("Posición", range(POSITIONS), key="pod")
            ok_del  = st.form_submit_button("Retirar")
            if ok_del:
                if shelves[aisle_d][pos_d] != "—":
                    removed = shelves[aisle_d][pos_d]
                    shelves[aisle_d][pos_d] = "—"
                    st.success(f"Retirado: '{removed}'")
                else:
                    st.warning("La posición ya está vacía.")

    # Tabla visual del almacén
    st.markdown("---")
    st.markdown("**Mapa del almacén:**")
    headers = ["Pasillo / Pos"] + [f"Pos {i}" for i in range(POSITIONS)]
    rows    = [[f"{i} — {AISLES[i]}"] + shelves[i] for i in range(len(AISLES))]
    st.dataframe(pd.DataFrame(rows, columns=headers), use_container_width=True, hide_index=True)
