import streamlit as st
import pandas as pd
import math

# ======================================================
# CONFIGURACION
# ======================================================

st.set_page_config(
    page_title="ENTREGA DE BANCOS",
    page_icon="📋",
    layout="wide"
)

# ======================================================
# ESTILOS
# ======================================================

st.markdown("""
<style>

.main {
    background-color: #f5f7fa;
}

.ventana-titulo {
    text-align: center;
    font-size: 28px;
    font-weight: bold;
    margin-bottom: 20px;
    color: #1f4e79;
}

.resultado {
    padding: 18px;
    border-radius: 15px;
    text-align: center;
    font-size: 22px;
    font-weight: bold;
    color: white;
    margin-top: 20px;
}

.valor-puntaje {
    text-align: center;
    font-size: 24px;
    font-weight: bold;
    color: #1f4e79;
    margin-top: -10px;
    margin-bottom: 20px;
}

/* Titulo del Criterio */
label[data-testid="stWidgetLabel"] p {
    font-size: 18px !important;
    font-weight: bold !important;
}

/* Opciones del radio */
div[data-testid="stRadio"] div[role="radiogroup"] label {
    font-size: 20px !important;
    font-weight: 500 !important;
    line-height: 1.5 !important;
}

/* Texto dentro de cada opción */
div[data-testid="stRadio"] div[role="radiogroup"] p {
    font-size: 18px !important;
    font-weight: 500 !important;
    line-height: 1.5 !important;
}

</style>
""", unsafe_allow_html=True)

# ======================================================
# TITULO
# ======================================================

st.title("📋 ENTREGA DE BANCOS")
st.markdown("---")

# ======================================================
# DATOS GENERALES
# ======================================================

d1, d2, d3 = st.columns(3)

with d1:
    fecha = st.text_input("Fecha")

with d2:
    fase = st.text_input("Fase")

with d3:
    nivel = st.text_input("Nivel")

st.markdown("---")

# ======================================================
# VENTANAS
# ======================================================

if "num_ventanas" not in st.session_state:
    st.session_state.num_ventanas = 3

c1, c2 = st.columns(2)

with c1:
    if st.button("➕ Agregar ventana"):
        st.session_state.num_ventanas += 1

with c2:
    if st.button("🗑️ Borrar ventana"):
        if st.session_state.num_ventanas > 1:
            st.session_state.num_ventanas -= 1

st.markdown("---")

# ======================================================
# FUNCIONES
# ======================================================

def parse_coord(valor):
    if valor.strip() == "":
        return 0.0
    try:
        return round(float(valor), 3)
    except:
        return 0.0

def calcular_longitud(p1, p2):
    x1, y1 = p1
    x2, y2 = p2
    return math.hypot(x2 - x1, y2 - y1)

# ======================================================
# COORDENADAS
# ======================================================

num_coords = st.session_state.num_ventanas + 1
coord_cols = st.columns(num_coords)

coordenadas = []

for i in range(num_coords):

    if i == 0:
        titulo = "Inicio V1"
    elif i == num_coords - 1:
        titulo = f"Fin V{num_coords-1}"
    else:
        titulo = f"Fin V{i} / Inicio V{i+1}"

    with coord_cols[i]:

        st.markdown(
            f"""
            <h4 style="
                text-align:center;
                color:#1f4e79;
                margin-bottom:15px;
                margin-top:10px;
            ">
                {titulo}
            </h4>
            """,
            unsafe_allow_html=True
        )

        x_txt = st.text_input(
            f"E {i}",
            key=f"x_{i}",
            placeholder="0.000"
        )

        y_txt = st.text_input(
            f"N {i}",
            key=f"y_{i}",
            placeholder="0.000"
        )

        x = parse_coord(x_txt)
        y = parse_coord(y_txt)

        coordenadas.append((x, y))

# ======================================================
# LONGITUDES
# ======================================================

cols_longitudes = st.columns(st.session_state.num_ventanas)

for i in range(st.session_state.num_ventanas):

    x1, y1 = coordenadas[i]
    x2, y2 = coordenadas[i + 1]

    longitud = calcular_longitud((x1, y1), (x2, y2))

    with cols_longitudes[i]:

        st.markdown(
            f"""
            <div style="
                text-align:center;
                font-size:24px;
                font-weight:bold;
                color:#1f4e79;
                margin-bottom:35px;
            ">
                L{i+1} = {longitud:.2f} m
            </div>
            """,
            unsafe_allow_html=True
        )

# ======================================================
# CRITERIOS
# ======================================================

criterios = {

    "ALTURA DEL TALUD": {
        "7.5m (7)": 7,
        "7.5 a 15m (5)": 5,
        "15 a 30m (4)": 4,
        "30 a 45m (2)": 2,
        ">45m (0)": 0
    },

    "ANCHO DE BANQUETA INFERIOR": {
        ">8m (7)": 7,
        "6 a 8m (5)": 5,
        "4 a 6m (3)": 3,
        "3 a 6m (1)": 1,
        "< 3m (0)": 0
    },

    "EFECTIVIDAD DE BANQUETA": {
        "Muy buena contención de rocas (7)": 7,
        "Las banquetas son suficientemente amplias (5)": 5,
        "La caída de rocas es controlada moderamente en la banqueta (4)": 4,
        "Ancho entre 2 y 4 metros - captación limitada de rocas (2)": 2,
        "No existe banqueta - al caer rocas  pasan directamente (0)": 0
    },

    "CONDICION DE CRESTA": {
        "Sin bloques colgados, sin cornizas o socavaciones (5)": 5,
        "Borde redondeado por la limpieza (4)": 4,
        "Algunos bloques colgados, poco asentamiento, algún desarrollo de socavación (2)": 2,
        "Material suspendido, notable asentamiento, agrietamiento y socavaciones (1)": 1,
        "Abundante roca colgada, socavaciones fuertes, agrietamiento bien desarrollado, asentamiento considerable (0)": 0
    },

    "LIMITACIONES DE ACCESO A CRESTA": {
        "Rampa principal libre de caída de rocas - sin deformaciones en la plataforma (5)": 5,
        "Rampa Principal está comprometida menos del 10%. Necesita poca nivelación (4)": 4,
        "Rampa Principal parcialmente angosta, entre 10 a 20% comprometido. Nivelar plataforma, clavar estacas o instalar señalización de alerta como advertencia (2)": 2,
        "Rampa principal comprometida entre 20% a 30% (1)": 1,
        "Rampa principal comprometida más del 30% (0)": 0
    },

    "TAMAÑO DE BLOQUES EN CRESTA": {
        "<0.10m": 5,
        "0.10 a 0.20m": 4,
        "0.20 a 0.30m": 3,
        "0.3 a 1.0m": 1,
        ">1.0m": 0
    },

    "LIMPIEZA DE TALUD": {
        "Sin rocas colgadas en el talud y/o cresta (7)": 7,
        "Los bloques son más o menos localizados (5)": 5,
        "La presencia de bloques es más o menos uniforme (4)": 4,
        "Bloques colgados en la cresta - material derramado a todo lo alto del talud (1)": 1,
        "Material fino y grandes bloques - mucho material acumulado en la cresta, talud y pata (0)": 0
    },

    "CARA DE BANCO": {
        "Diaclasas cerradas, huellas de las cañas (4)": 4,
        "Diaclasas abiertas, algunas medias cañas (3)": 3,
        "Diaclasas abiertas, grietas radiales (2)": 2,
        "Diaclasas abiertas y bloques removidos (1)": 1,
        "Bloques movilizados y agrietados (0)": 0
    },

    "PIE DE TALUD": {
        "No hay evidencia de toes sobrantes (4)": 4,
        "Toes menores a 2m (3)": 3,
        "Toes entre 2 a 3m (2)": 2,
        "Toes mayores a 3m (1)": 1,
        "Toes mayores a 3m, muy notorios (0)": 0
    },

    "GSI": {
        "80 - 100 (5)": 5,
        "60 - 80 (4)": 4,
        "50 - 60 (3)": 3,
        "30 - 50 (2)": 2,
        "< 30 (1)": 1
    },

    "CLIMA Y AGUA": {
        "Sin congelamiento y completamente seco (5)": 5,
        "Precipitaciones moderadas (4)": 4,
        "Precipitaciones o congelamiento sin presencia de agua (3)": 3,
        "Fuerte precipitación y congelamiento (2)": 2,
        "Permanente presencia de agua en el talud (0)": 0
    },

    "DESPRENDIMIENTOS": {
        "Sin caída de rocas (5)": 5,
        "Poca caída de rocas (4)": 4,
        "Caída ocasional de rocas (3)": 3,
        "Mucha caída de roca (2)": 2,
        "Caída constante de roca (0)": 0
    },

    "ESTADO DE COLMATACIÓN DE BANQUETAS INFERIORES": {
        "Sin presencia de rocas colgadas - banqueta con <20% colmatación (5)": 5,
        "Poca presencia de rocas colgadas - banqueta con <40% colmatación (4)": 4,
        "Regular presencia de rocas colgadas - banqueta con <60% colmatación (3)": 3,
        "Mucha presencia de rocas colgadas - banqueta con <80% colmatación (2)": 2,
        "Banqueta completamente colmatada - rocas colgadas en cresta (0)": 0
    },

    "ESTRUCTURAS GEOLÓGICAS COMPLEJAS CON RIESGO DE DESLIZAMIENTO": {
        "Sin presencia (5)": 5,
        "Pocas estructuras geólogicas no alteradas (4)": 4,
        "Regular presencia de estructuras geólogicas (3)": 3,
        "Muchas estructuras geológicas y alteradas (2)": 2,
        "Fracturas alteradas y con riesgo alto de caida (0)": 0
    }
}

# ======================================================
# EVALUACION
# ======================================================

columnas = st.columns(st.session_state.num_ventanas)

resultados_totales = []

for idx in range(st.session_state.num_ventanas):

    ventana = f"V{idx+1}"

    i1 = idx
    i2 = idx + 1

    x1, y1 = coordenadas[i1]
    x2, y2 = coordenadas[i2]

    longitud = calcular_longitud((x1, y1), (x2, y2))

    resultados = {}

    with columnas[idx]:

        st.markdown(
            f'<div class="ventana-titulo">{ventana}</div>',
            unsafe_allow_html=True
        )

        for criterio, opciones in criterios.items():

            criterio_id = f"{ventana}_{criterio}"

            seleccion = st.radio(
                criterio,
                list(opciones.keys()),
                key=f"select_{criterio_id}"
            )

            valor_base = opciones[seleccion]

            usar_manual = st.checkbox(
                "Valor específico",
                key=f"manual_{criterio_id}"
            )

            max_valor = max(opciones.values())

            valor_final = valor_base

            if usar_manual:

                valor_manual = st.number_input(
                    "Ingrese valor",
                    min_value=0.0,
                    step=0.1,
                    format="%.1f",
                    key=f"manual_input_{criterio_id}"
                )

                if valor_manual > max_valor:

                    st.markdown(
                        """
                        <style>
                        div[data-baseweb="input"] input {
                            border: 2px solid red !important;
                            background-color: #ffe6e6 !important;
                        }
                        </style>
                        """,
                        unsafe_allow_html=True
                    )

                    st.error(f"El valor máximo permitido es {max_valor}")
                    valor_final = 0

                else:
                    valor_final = round(valor_manual, 1)

            st.markdown(
                f"""
                <div class="valor-puntaje">
                    {valor_final}
                </div>
                """,
                unsafe_allow_html=True
            )

            resultados[criterio] = valor_final

        total_fc = sum(float(v) for v in resultados.values())

        if total_fc == 76:
            clasificacion = "MUY BAJO"
            color = "#66ff33"  # Verde brillante

        elif total_fc >= 58:
            clasificacion = "BAJO"
            color = "#b7d8b7"  # Verde claro

        elif total_fc >= 41:
            clasificacion = "MODERADO"
            color = "#ffff00"  # Amarillo

        elif total_fc >= 21:
            clasificacion = "ALTO"
            color = "#ffcc00"  # Naranja/amarillo oscuro

        else:
            clasificacion = "MUY ALTO"
            color = "#ff0000"  # Rojo

        st.markdown(
            f"""
            <div class="resultado" style="background-color:{color};">
                FC ({ventana}) = {total_fc:.1f}<br>
                {clasificacion}
            </div>
            """,
            unsafe_allow_html=True
        )

        resultados_totales.append({
            "VENTANA": ventana,
            "E_INICIO": x1,
            "N_INICIO": y1,
            "E_FIN": x2,
            "N_FIN": y2,
            "LONGITUD_M": round(longitud, 2),
            **resultados,
            "FACTOR_CONDICIÓN": total_fc,
            "CLASIFICACION": clasificacion
        })

# ======================================================
# EXPORTAR
# ======================================================

st.markdown("---")

df_export = pd.DataFrame(resultados_totales)

df_geom = df_export[[
    "VENTANA",
    "E_INICIO",
    "N_INICIO",
    "E_FIN",
    "N_FIN",
    "LONGITUD_M"
]]

df_geom_T = df_geom.set_index("VENTANA").T

inicio_criterios = "ALTURA DEL TALUD"

keys = list(criterios.keys())
cols_usar = keys[keys.index(inicio_criterios):]

# Crear RESULTADO DE VOLADURA = CARA DE BANCO + PIE DE TALUD

df_export["RESULTADO DE VOLADURA"] = (
    df_export["CARA DE BANCO"] +
    df_export["PIE DE TALUD"]
)

# Lista de criterios sin CARA DE BANCO ni PIE DE TALUD
cols_export = [
    c for c in cols_usar
    if c not in ["CARA DE BANCO", "PIE DE TALUD"]
]

# Insertar RESULTADO DE VOLADURA en la posición donde estaba CARA DE BANCO
idx_voladura = cols_export.index("LIMPIEZA DE TALUD") + 1

cols_export.insert(idx_voladura, "RESULTADO DE VOLADURA")

df_criterios = df_export[
    ["VENTANA"] +
    cols_export +
    ["FACTOR_CONDICIÓN"] +
    ["CLASIFICACION"]
]

df_criterios_T = df_criterios.set_index("VENTANA").T

csv_texto = f"FECHA,{fecha}\nFASE,{fase}\nNIVEL,{nivel}\n\n"

csv_texto += "=== COORDENADAS Y LONGITUDES ===\n"
csv_texto += df_geom_T.to_csv()
csv_texto += "\n=== CRITERIOS ===\n"
csv_texto += df_criterios_T.to_csv()

st.download_button(
    "⬇ Descargar CSV",
    data=csv_texto,
    file_name="factor_condicion.csv",
    mime="text/csv"
)

