from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, Optional

from flask import Flask, render_template, request, redirect, url_for, flash

from capacidad import load_plan_from_dict, compute_line_load


def create_app() -> Flask:
    app = Flask(__name__)
    app.secret_key = "dev-secret-key"  # Cambiar en producción

    @app.get("/")
    def index():
        default_period = 480
        default_ops = 20
        default_eff = 1.0
        sample_plan: Dict[str, object] = {
            "period_minutes": default_period,
            "operators_available": default_ops,
            "efficiency": default_eff,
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
        return render_template(
            "index.html",
            default_period=default_period,
            default_ops=default_ops,
            default_eff=default_eff,
            sample_json=json.dumps(sample_plan, ensure_ascii=False, indent=2),
        )

    @app.post("/calculate")
    def calculate():
        try:
            period_minutes = float(request.form.get("period_minutes", "480") or 480)
            operators = int(request.form.get("operators", "0") or 0)
            efficiency = float(request.form.get("efficiency", "1.0") or 1.0)
        except Exception:
            flash("Parámetros inválidos", "error")
            return redirect(url_for("index"))

        data: Optional[Dict[str, object]] = None

        json_text = request.form.get("json_text", "").strip()
        file = request.files.get("json_file")

        if file and file.filename:
            try:
                data = json.load(file.stream)
            except Exception as e:
                flash(f"Error leyendo JSON subido: {e}", "error")
                return redirect(url_for("index"))
        elif json_text:
            try:
                data = json.loads(json_text)
            except Exception as e:
                flash(f"Error en JSON de la caja de texto: {e}", "error")
                return redirect(url_for("index"))
        else:
            flash("No se proporcionó JSON. Usando plantilla por defecto.", "warning")
            data = {
                "period_minutes": period_minutes,
                "operators_available": operators,
                "efficiency": efficiency,
                "references": [],
            }

        # Sobrescribir parámetros desde el formulario
        data["period_minutes"] = period_minutes
        data["operators_available"] = operators
        data["efficiency"] = efficiency

        plan = load_plan_from_dict(data)
        result = compute_line_load(plan)

        return render_template("result.html", result=result, data=data)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)