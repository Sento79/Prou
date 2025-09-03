from __future__ import annotations

import json
from io import StringIO
from typing import Dict

import streamlit as st

from capacidad import load_plan_from_dict, compute_line_load, plan_to_dataframe

st.set_page_config(page_title="Capacidad de Línea", page_icon="📈", layout="wide")

st.title("📈 Carga de Capacidad de Línea de Tarjetas Electrónicas")

with st.sidebar:
    st.header("Parámetros del período")
    default_period = 480
    default_ops = 20
    default_eff = 1.0

    period_minutes = st.number_input("Minutos por operario en el período", min_value=1, value=default_period)
    operators = st.number_input("Operarios disponibles", min_value=0, value=default_ops)
    efficiency = st.number_input("Eficiencia (0-1)", min_value=0.0, max_value=1.0, value=default_eff, step=0.05)

    st.markdown("---")
    st.subheader("Cargar plan desde JSON")
    uploaded = st.file_uploader("Sube un JSON con el plan", type=["json"])

sample_plan: Dict[str, object] = {
    "period_minutes": period_minutes,
    "operators_available": operators,
    "efficiency": efficiency,
    "references": [
        {
            "name": "REF-100",
            "demand_units": 200,
            "processes": [
                {"name": "SMT", "time_per_unit_min": 0.8, "operators_required": 2},
                {"name": "AOI", "time_per_unit_min": 0.2, "operators_required": 1},
                {"name": "THT", "time_per_unit_min": 1.1, "operators_required": 3},
            ],
        },
        {
            "name": "REF-200",
            "demand_units": 150,
            "processes": [
                {"name": "SMT", "time_per_unit_min": 0.6, "operators_required": 2},
                {"name": "Conform", "time_per_unit_min": 0.4, "operators_required": 1},
            ],
        },
    ],
}

if uploaded is not None:
    try:
        data = json.load(uploaded)
        data["period_minutes"] = period_minutes
        data["operators_available"] = operators
        data["efficiency"] = efficiency
    except Exception as e:
        st.error(f"Error leyendo JSON: {e}")
        data = sample_plan
else:
    data = sample_plan

plan = load_plan_from_dict(data)
result = compute_line_load(plan)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Min-op requeridos", f"{result['required_operator_minutes']:.0f}")
col2.metric("Min-op disponibles", f"{result['available_operator_minutes']:.0f}")
col3.metric("Carga", f"{result['load_ratio']*100:.1f}%")
col4.metric("Operarios necesarios", f"{result['operators_needed_exact']:.2f}")

st.subheader("Desglose por referencia")
ref_table = result["references"]
st.dataframe(ref_table, use_container_width=True)

st.subheader("Plan (procesos)")
df = plan_to_dataframe(plan)
if df is not None:
    st.dataframe(df, use_container_width=True)
else:
    st.info("Instala pandas para ver esta tabla: pip install pandas")

st.markdown("---")
example_json = json.dumps(sample_plan, ensure_ascii=False, indent=2)
st.download_button("Descargar plantilla JSON", data=example_json, file_name="plan_ejemplo.json", mime="application/json")