from __future__ import annotations

import pandas as pd
from bodhai_api.core.errors import InvalidOperation
from bodhai_api.schemas.analyze import PlanStep


def execute_plan(df: pd.DataFrame, plan: list[PlanStep]) -> dict:
    out: dict = {}

    for i, step in enumerate(plan):
        key = f"step_{i+1}_{step.op}"

        if step.op == "describe":
            out[key] = df.describe(include="all").fillna("").to_dict()

        elif step.op == "head":
            n = step.n or 5
            out[key] = df.head(n).to_dict(orient="records")

        elif step.op == "value_counts":
            if not step.column:
                raise InvalidOperation("value_counts requires a column")
            n = step.n or 20
            vc = df[step.column].value_counts(dropna=False).head(n)
            out[key] = [{"value": str(idx), "count": int(val)} for idx, val in vc.items()]

        else:
            raise InvalidOperation(f"Unsupported op: {step.op}")

    return out