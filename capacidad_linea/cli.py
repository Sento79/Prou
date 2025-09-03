from __future__ import annotations

import json
from pathlib import Path
from typing import Optional

import typer
from rich.console import Console
from rich.table import Table

from capacidad import load_plan_from_dict, compute_line_load

app = typer.Typer(add_completion=False)
console = Console()


def _print_results(result: dict) -> None:
    console.rule("Resultado de Carga de Capacidad")
    console.print(f"[bold]Minutos-operario requeridos:[/bold] {result['required_operator_minutes']:.2f}")
    console.print(f"[bold]Minutos-operario disponibles:[/bold] {result['available_operator_minutes']:.2f}")
    console.print(f"[bold]Carga:[/bold] {result['load_ratio']*100:.2f}%")
    console.print(f"[bold]Operarios necesarios (exacto):[/bold] {result['operators_needed_exact']:.2f}")
    console.print(f"[bold]Brecha de operarios:[/bold] {result['operators_gap']:.2f}")

    table = Table(title="Desglose por referencia")
    table.add_column("Referencia")
    table.add_column("Demanda (u)", justify="right")
    table.add_column("Min-op/u", justify="right")
    table.add_column("Min-op requeridos", justify="right")

    for item in result["references"]:
        table.add_row(
            str(item["reference"]),
            f"{item['demand_units']:.2f}",
            f"{item['op_min_per_unit']:.4f}",
            f"{item['required_op_min']:.2f}",
        )
    console.print(table)


@app.command()
def run(
    input: Path = typer.Option(..., exists=True, dir_okay=False, help="Ruta a JSON del plan"),
    period_minutes: Optional[float] = typer.Option(None, help="Minutos por operario en el período"),
    operators: Optional[int] = typer.Option(None, help="Operarios disponibles en la línea"),
    efficiency: Optional[float] = typer.Option(None, help="Eficiencia global (0-1)"),
) -> None:
    """Ejecuta el cálculo de capacidad leyendo un plan JSON."""
    with input.open("r", encoding="utf-8") as f:
        data = json.load(f)

    if period_minutes is not None:
        data["period_minutes"] = period_minutes
    if operators is not None:
        data["operators_available"] = operators
    if efficiency is not None:
        data["efficiency"] = efficiency

    plan = load_plan_from_dict(data)
    result = compute_line_load(plan)
    _print_results(result)


if __name__ == "__main__":
    app()