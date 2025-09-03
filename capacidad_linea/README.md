# Aplicación de Carga de Capacidad de Línea

Esta herramienta calcula la carga de capacidad de una línea de tarjetas electrónicas considerando que cada referencia (producto) tiene procesos con tiempos y operarios requeridos.

## Requisitos

- Python 3.10+
- Instalar dependencias:

```bash
pip install -r requirements.txt
```

## Ejecutar interfaz (Streamlit)

```bash
streamlit run app/streamlit_app.py
```

## Ejecutar por línea de comandos (CLI)

```bash
python cli.py --input sample_data/plan.json
```

Parámetros opcionales:

- `--period-minutes 480` Minutos disponibles por operario en el período
- `--operators 20` Número de operarios disponibles en la línea
- `--efficiency 0.9` Eficiencia global (0-1)

## Formato de datos (JSON)

```json
{
  "period_minutes": 480,
  "operators_available": 20,
  "efficiency": 1.0,
  "references": [
    {
      "name": "REF-100",
      "demand_units": 200,
      "processes": [
        {"name": "SMT", "time_per_unit_min": 0.8, "operators_required": 2},
        {"name": "AOI", "time_per_unit_min": 0.2, "operators_required": 1},
        {"name": "THT", "time_per_unit_min": 1.1, "operators_required": 3}
      ]
    }
  ]
}
```

## Conceptos de cálculo

- Minutos-operario requeridos por referencia = demanda × Σ (tiempo_por_unidad × operarios_requeridos)
- Minutos-operario disponibles en la línea = operarios_disponibles × minutos_por_operario × eficiencia
- Carga (%) = requeridos / disponibles
- Operarios necesarios = requeridos / (minutos_por_operario × eficiencia)

## Licencia

MIT