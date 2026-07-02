import streamlit as st
import pandas as pd
import math
from openpyxl import load_workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.drawing.image import Image
from io import BytesIO

st.set_page_config(
    page_title="Formatos - Geotecnia",
    page_icon="📋",
    layout="wide"
)

st.markdown("""
<style>

/* Separación entre pestañas */
button[data-baseweb="tab"]{
    margin-right:30px;      /* separación horizontal */
    padding:10px 30px;      /* tamaño del botón */
    border-radius:10px;     /* opcional: esquinas redondeadas */
}

/* Tamaño de las pestañas */
button[data-baseweb="tab"] p{
    font-size:24px !important;
    font-weight:bold !important;
}

</style>
""", unsafe_allow_html=True)

tab1, tab2 = st.tabs([
    "Entrega de Bancos",
    "Factor de Condición"
])

with tab1:

    st.title("ENTREGA DE BANCOS")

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

    st.markdown("---")

    # ======================================================
    # DATOS GENERALES
    # ======================================================

    d1, d2, d3 = st.columns(3)

    with d1:
        fecha = st.text_input("Fecha", key="t1_fecha")

    with d2:
        geotecnico = st.text_input("Geotécnico", key="t1_geotecnico")

    with d3:
        fase = st.text_input("Fase", key="t1_fase")

    d4, d5, d6 = st.columns(3)

    with d4:
        sector = st.text_input("Sector", key="t1_sector")

    with d5:
        malla = st.text_input("Malla", key="t1_malla")

    with d6:
        nivel = st.text_input("Nivel", key="t1_nivel")

    st.markdown("---")

    # ======================================================
    # VENTANAS
    # ======================================================

    if "num_ventanas_tab1" not in st.session_state:
        st.session_state.num_ventanas_tab1 = 3

    c1, c2 = st.columns(2)

    with c1:
        if st.button("➕ Agregar ventana", key="t1_add"):
            st.session_state.num_ventanas_tab1 += 1

    with c2:
        if st.button("🗑️ Borrar ventana", key="t1_del"):
            if st.session_state.num_ventanas_tab1 > 1:
                st.session_state.num_ventanas_tab1 -= 1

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

    num_coords = st.session_state.num_ventanas_tab1 + 1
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
                key=f"t1_x_{i}",
                placeholder="0.000"
            )

            y_txt = st.text_input(
                f"N {i}",
                key=f"t1_y_{i}",
                placeholder="0.000"
            )

            x = parse_coord(x_txt)
            y = parse_coord(y_txt)

            coordenadas.append((x, y))

    # ======================================================
    # LONGITUDES
    # ======================================================

    cols_longitudes = st.columns(st.session_state.num_ventanas_tab1)

    for i in range(st.session_state.num_ventanas_tab1):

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

        "ANCHO DEL CATCH BENCH": {
            "100% disponible (7)": 7,
            "75% disponible (4)": 4,
            "50% disponible (3)": 3,
            "<50% disponible (1)": 1,
            "<2.0 m disponible (0)": 0
        },

        "EFECTIVIDAD DEL CATCH BENCH": {
            "Muy buena contención de rocas (7)": 7,
            "Banquetas suficientemente amplias (5)": 5,
            "Caída de rocas controlada moderamente por la banqueta (4)": 4,
            "Ancho entre 2 y 4 metros - captación limitada de rocas (1)": 1,
            "No existe banqueta - al caer rocas  pasan directamente (0)": 0
        },

        "CONDICION DE CRESTA": {
            "Sin bloques colgados, sin cornizas o socavaciones (7)": 7,
            "Borde redondeado por limpieza (5)": 5,
            "Algunos bloques colgados, poco asentamiento, algo de socavación (3)": 3,
            "Material suspendido, notable asentamiento, agrietamiento y socavaciones (1)": 1,
            "Abundante roca colgada, socavaciones fuertes, agrietamiento bien desarrollado, asentamiento considerable (0)": 0
        },

        "ACCESO INFRAYACENTE COMPROMETIDO": {
            "Rampa principal libre de caída de rocas - sin deformaciones en la plataforma (5)": 5,
            "Rampa Principal está comprometida menos del 10%. Necesita poca nivelación (4)": 4,
            "Rampa Principal parcialmente angosta, entre 10 a 20% comprometido. Nivelar plataforma, clavar estacas o instalar señalización de alerta como advertencia (2)": 2,
            "Rampa principal comprometida entre 20% a 30% (1)": 1,
            "Rampa principal comprometida más del 30% (0)": 0
        },

        "TAMAÑO DE BLOQUES EN CRESTA": {
            "<0.10m (6)": 6,
            "0.10 a 0.20m (4)": 4,
            "0.20 a 0.30m (3)": 3,
            "0.3 a 1.0m (1)": 1,
            ">1.0m (0)": 0
        },

        "LIMPIEZA DE TALUD": {
            "Sin rocas colgadas (7)": 7,
            "Bloques más o menos localizados (5)": 5,
            "Presencia de bloques es más o menos uniforme (4)": 4,
            "Bloques colgados en la cresta (1)": 1,
            "Mucho material acumulado en la cresta y talud (0)": 0
        },

        "CARA DE BANCO": {
            "Diaclasas cerradas, huellas de las cañas (4)": 4,
            "Diaclasas abiertas, algunas medias cañas (3)": 3,
            "Diaclasas abiertas, grietas radiales (2)": 2,
            "Diaclasas abiertas y bloques removidos (1)": 1,
            "Bloques movilizados y agrietados (0)": 0
        },

        "PIE DE TALUD": {
            "Toes menores a 2m (3)": 3,
            "Toes entre 2 a 3m (2)": 2,
            "Toes mayores a 3m (1)": 1,
            "Toes mayores a 3m, muy notorios (0)": 0
        },

        "GSI": {
            "70 - 100 (6)": 6,
            "50 - 70 (5)": 5,
            "40 - 50 (3)": 3,
            "< 40 (0)": 0
        },

        "CLIMA Y AGUA": {
            "Sin congelamiento y completamente seco (5)": 5,
            "Precipitaciones moderadas (4)": 4,
            "Precipitaciones o congelamiento sin presencia de agua (2)": 2,
            "Fuerte precipitación y congelamiento (1)": 1,
            "Permanente presencia de agua en el talud (0)": 0
        },

        "DESPRENDIMIENTOS": {
            "Sin caída de rocas (6)": 6,
            "Caída ocasional de rocas (4)": 4,
            "Caída de rocas una vez por semana (3)": 3,
            "Caída diaria de roca (2)": 2,
            "Caída constante de roca (0)": 0
        },

    }

    # ======================================================
    # EVALUACION
    # ======================================================

    columnas = st.columns(st.session_state.num_ventanas_tab1)

    resultados_totales = []

    for idx in range(st.session_state.num_ventanas_tab1):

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

            comentario = st.text_area(
                "Comentario de la ventana",
                key=f"comentario_V{idx+1}",
                placeholder="Escribe observaciones de esta ventana..."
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

            if total_fc >= 61:
                clasificacion = "MUY BUENO"
                color = "#00FF00"  # Verde brillante

            elif total_fc >= 46:
                clasificacion = "BUENO"
                color = "#00FFFF"  # Celeste

            elif total_fc >= 26:
                clasificacion = "REGULAR"
                color = "#FFFF00"  # Amarillo

            elif total_fc >= 6:
                clasificacion = "FUERTE"
                color = "#FF6600"  # Naranja/amarillo oscuro

            else:
                clasificacion = "MALO"
                color = "#FF0000"  # Rojo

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
                "CLASIFICACION": clasificacion,
                "COLOR": color,
                "COMENTARIO": comentario
            })

    st.markdown("---")
    st.subheader("📷 Imágenes del banco")

    img1_file = st.file_uploader("Imagen 1", type=["png", "jpg", "jpeg"], key="img1")
    img2_file = st.file_uploader("Imagen 2", type=["png", "jpg", "jpeg"], key="img2")

    # ======================================================
    # EXPORTAR CSV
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
    csv_texto += "\n=== COMENTARIOS POR VENTANA ===\n\n"

    for r in resultados_totales:
        csv_texto += f"{r['VENTANA']}, {r.get('COMENTARIO','')}\n"

    st.download_button(
        "⬇ Descargar CSV",
        data=csv_texto,
        file_name="Entrega_banco.csv",
        mime="text/csv",
        key="t1_download_csv"
    )

    # ======================================================
    # EXPORTAR EXCEL
    # ======================================================

    wb = load_workbook("Formato.xlsx")
    ws = wb.active

    centrado = Alignment(horizontal="center", vertical="center")

    fuente = Font(
        name="Trebuchet MS",
        size=10
    )

    ws["B5"] = fecha
    ws["B6"] = geotecnico
    ws["D5"] = fase
    ws["D6"] = sector
    ws["B7"] = malla
    ws["I7"] = nivel  # o el nombre que quieras

    for celda in ["B5", "B6", "D5", "D6", "B7", "I7"]:
        ws[celda].font = fuente

    # V1 (inicio)
    if len(resultados_totales) > 0:
        v1 = resultados_totales[0]

        ws["I5"] = v1["E_INICIO"]
        ws["I6"] = v1["N_INICIO"]

    # Última ventana
    if len(resultados_totales) > 0:
        v_last = resultados_totales[-1]

        ws["K5"] = v_last["E_FIN"]
        ws["K6"] = v_last["N_FIN"]

    bloques = [
        ("C", 27),  # V1
        ("G", 27),  # V2
        ("K", 27)   # V3
    ]

    for i, (col, fila_inicio) in enumerate(bloques):

        if i >= len(resultados_totales):
            break

        r = resultados_totales[i]

        ws[f"{col}{fila_inicio}"] = r["E_INICIO"]
        ws[f"{col}{fila_inicio + 1}"] = r["N_INICIO"]
        ws[f"{col}{fila_inicio + 2}"] = r["E_FIN"]
        ws[f"{col}{fila_inicio + 3}"] = r["N_FIN"]

    def hex_to_argb(hex_color):
        return "FF" + hex_color.replace("#", "")

    columnas_excel = ["E24", "F24", "G24"]

    for i, r in enumerate(resultados_totales[:3]):

        color_hex = r["COLOR"]

        fill = PatternFill(
            start_color=hex_to_argb(color_hex),
            end_color=hex_to_argb(color_hex),
            fill_type="solid"
        )

        celda = columnas_excel[i]
        ws[celda].fill = fill

    df_tabla = df_criterios.set_index("VENTANA").T.fillna("")

    fila_inicio = 12
    col_inicio = 5

    for i, row in enumerate(df_tabla.index):
        for j, col in enumerate(df_tabla.columns):

            valor = df_tabla.loc[row, col]

            if valor == "" or pd.isna(valor):
                valor = ""
            else:
                try:
                    valor = float(valor)
                except:
                    valor = str(valor)

            cell = ws.cell(
                row=fila_inicio + i,
                column=col_inicio + j,
                value=valor
            )

            cell.alignment = centrado
            cell.font = fuente


    fila_comentario = 34

    for i, r in enumerate(resultados_totales):

        celda = ws[f"B{fila_comentario + i}"]
        celda.value = r["COMENTARIO"]
        celda.font = fuente

    img1 = None
    img2 = None

    if img1_file is not None:
        img1 = Image(BytesIO(img1_file.read()))
        img1.width = 300
        img1.height = 200

    if img2_file is not None:
        img2 = Image(BytesIO(img2_file.read()))
        img2.width = 300
        img2.height = 200

    if img1 is not None:
        ws.add_image(img1, "B43")

    if img2 is not None:
        ws.add_image(img2, "G43")

    output = BytesIO()
    wb.save(output)
    output.seek(0)

    st.download_button(
        "⬇ Descargar Excel",
        data=output,
        file_name="Entrega_banco.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        key="t1_download_excel"
    )

with tab2:

    st.title("FACTOR DE CONDICIÓN")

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

        </style>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # ======================================================
    # DATOS GENERALES
    # ======================================================

    d1, d2, d3 = st.columns(3)

    with d1:
        fecha = st.text_input("Fecha", key="t2_fecha")

    with d2:
        fase = st.text_input("Fase", key="t2_fase")

    with d3:
        nivel = st.text_input("Nivel", key="t2_nivel")

    st.markdown("---")

    # ======================================================
    # VENTANAS
    # ======================================================

    if "num_ventanas_tab2" not in st.session_state:
        st.session_state.num_ventanas_tab2 = 3

    c1, c2 = st.columns(2)

    with c1:
        if st.button("➕ Agregar ventana", key="t2_add"):
            st.session_state.num_ventanas_tab2 += 1

    with c2:
        if st.button("🗑️ Borrar ventana", key="t2_del"):
            if st.session_state.num_ventanas_tab2 > 1:
                st.session_state.num_ventanas_tab2 -= 1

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

    num_coords = st.session_state.num_ventanas_tab2 + 1
    coord_cols = st.columns(num_coords)

    coordenadas = []

    for i in range(num_coords):

        if i == 0:
            titulo = "Inicio V1"
        elif i == num_coords - 1:
            titulo = f"Fin V{num_coords - 1}"
        else:
            titulo = f"Fin V{i} / Inicio V{i + 1}"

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
                key=f"t2_x_{i}",
                placeholder="0.000"
            )

            y_txt = st.text_input(
                f"N {i}",
                key=f"t2_y_{i}",
                placeholder="0.000"
            )

            x = parse_coord(x_txt)
            y = parse_coord(y_txt)

            coordenadas.append((x, y))

    # ======================================================
    # LONGITUDES
    # ======================================================

    cols_longitudes = st.columns(st.session_state.num_ventanas_tab2)

    for i in range(st.session_state.num_ventanas_tab2):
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
                        L{i + 1} = {longitud:.2f} m
                    </div>
                    """,
                unsafe_allow_html=True
            )

    # ======================================================
    # CRITERIOS
    # ======================================================

    criterios = {

        "Medias cañas (20%)": {
            "Muy Bueno (más de 80%)": 20,
            "Bueno (70-80%)": 15,
            "Bueno (60-70%)": 12,
            "Regular (50-60%)": 8,
            "Malo (30-50%)": 5,
            "Muy Malo (10-30%)": 2,
            "Muy Malo (menos de 10%)": 0
        },

        "Grietas inducidas en roca intacta (15%)": {
            "Muy Bueno (menos de 1 por m3)": 15,
            "Bueno (2 por m3)": 13,
            "Regular (3 por m3)": 7,
            "Malo (4 por m3)": 3,
            "Muy Malo (más de 5 por m3)": 0
        },

        "Discontinuidades abiertas (10%)": {
            "Muy Bueno (todo cerrado)": 10,
            "Bueno": 8,
            "Regular": 5,
            "Malo": 2,
            "Muy Malo (muchas abiertas)": 0
        },

        "Bloques inestables (20%)": {
            "Muy Bueno (sin bloques)": 20,
            "Bueno (algunos bloques pequeños)": 15,
            "Regular (bloques grandes)": 10,
            "Malo (muchos bloques)": 0
        },

        "Geometría del Talud (20%)": {
            "Muy Bueno (recto)": 20,
            "Bueno (TOE duro)": 10,
            "Regular (cresta saliente)": 5,
            "Malo (irregular)": 0
        },

        "Condición de Cresta (15%)": {
            "Muy Bueno (logrado)": 15,
            "Bueno (menos de 1m de pérdida)": 12,
            "Regular (1-2m de pérdida)": 10,
            "Malo (2-3m de pérdida)": 5,
            "Muy Malo (mayor de 3m de pérdida)": 0
        }
    }

    # ======================================================
    # EVALUACION
    # ======================================================

    columnas = st.columns(st.session_state.num_ventanas_tab2)

    resultados_totales = []

    for idx in range(st.session_state.num_ventanas_tab2):

        ventana = f"V{idx + 1}"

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

            if total_fc >= 70:
                clasificacion = "BUENO"
                color = "#28a745"

            elif total_fc >= 45:
                clasificacion = "REGULAR"
                color = "#ffc107"

            else:
                clasificacion = "MALO"
                color = "#dc3545"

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

    csv_texto = f"FECHA,{fecha}\nFASE,{fase}\nNIVEL,{nivel}\n\n"

    csv_texto += df_export.to_csv(index=False)

    st.download_button(
        "⬇ Descargar CSV",
        data=csv_texto,
        file_name="Factor_Condicion.csv",
        mime="text/csv",
        key="t2_download_csv"
    )

