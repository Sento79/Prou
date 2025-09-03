from __future__ import annotations

from typing import Dict, List

from .models import LinePlan, ReferencePlan, ProcessStep


def compute_reference_operator_minutes(reference: ReferencePlan) -> float:
    per_unit = reference.total_operator_minutes_per_unit()
    return float(reference.demand_units) * per_unit


def compute_line_load(plan: LinePlan) -> Dict[str, object]:
    ref_breakdown: List[Dict[str, object]] = []
    required_total = 0.0

    for ref in plan.references:
        req = compute_reference_operator_minutes(ref)
        required_total += req
        ref_breakdown.append({
            "reference": ref.name,
            "demand_units": ref.demand_units,
            "op_min_per_unit": ref.total_operator_minutes_per_unit(),
            "required_op_min": req,
        })

    available = plan.available_operator_minutes()
    load_ratio = (required_total / available) if available > 0 else 0.0
    operators_needed_exact = (
        (required_total / (plan.period_minutes * plan.efficiency))
        if plan.period_minutes * plan.efficiency > 0
        else 0.0
    )
    operators_gap = operators_needed_exact - float(plan.operators_available)

    return {
        "required_operator_minutes": required_total,
        "available_operator_minutes": available,
        "load_ratio": load_ratio,
        "operators_needed_exact": operators_needed_exact,
        "operators_gap": operators_gap,
        "references": ref_breakdown,
    }


def load_plan_from_dict(d: Dict[str, object]) -> LinePlan:
    period = float(d.get("period_minutes", 480))
    operators = int(d.get("operators_available", 0))
    eff = float(d.get("efficiency", 1.0))
    refs_in = d.get("references", []) or []
    refs: List[ReferencePlan] = []
    for r in refs_in:
        procs_data = r.get("processes", []) or []
        procs = [
            ProcessStep(
                name=str(p.get("name", "Proceso")),
                time_per_unit_min=float(p.get("time_per_unit_min", 0.0)),
                operators_required=int(p.get("operators_required", 1)),
            )
            for p in procs_data
        ]
        refs.append(
            ReferencePlan(
                name=str(r.get("name", "REF")),
                demand_units=float(r.get("demand_units", 0)),
                processes=procs,
            )
        )
    return LinePlan(period_minutes=period, operators_available=operators, efficiency=eff, references=refs)


def flatten_plan_to_rows(plan: LinePlan) -> List[Dict[str, object]]:
    rows: List[Dict[str, object]] = []
    for ref in plan.references:
        for p in ref.processes:
            rows.append({
                "reference": ref.name,
                "demand_units": ref.demand_units,
                "process": p.name,
                "time_per_unit_min": p.time_per_unit_min,
                "operators_required": p.operators_required,
            })
    return rows


def plan_to_dataframe(plan: LinePlan):
    try:
        import pandas as pd
    except Exception:  # pragma: no cover
        return None
    rows = flatten_plan_to_rows(plan)
    return pd.DataFrame(rows)