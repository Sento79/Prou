from __future__ import annotations

from dataclasses import dataclass, field
from typing import List


@dataclass
class ProcessStep:
    name: str
    time_per_unit_min: float
    operators_required: int

    def operator_minutes_per_unit(self) -> float:
        return float(self.time_per_unit_min) * float(self.operators_required)


@dataclass
class ReferencePlan:
    name: str
    demand_units: float
    processes: List[ProcessStep] = field(default_factory=list)

    def total_operator_minutes_per_unit(self) -> float:
        return sum(p.operator_minutes_per_unit() for p in self.processes)


@dataclass
class LinePlan:
    period_minutes: float
    operators_available: int
    efficiency: float = 1.0
    references: List[ReferencePlan] = field(default_factory=list)

    def available_operator_minutes(self) -> float:
        return float(self.operators_available) * float(self.period_minutes) * float(self.efficiency)