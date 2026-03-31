from __future__ import annotations

import re
import pandas as pd
from bodhai_api.schemas.analyze import PlanStep


def plan_from_question(df: pd.DataFrame, question: str) -> list[PlanStep]:
    q = question.strip().lower()

    if "describe" in q or "summary" in q:
        return [PlanStep(op="describe")]

    if "head" in q or "first rows" in q or "first 5" in q:
        return [PlanStep(op="head", n=5)]

    m = re.search(r"(count by|value counts)\s+([a-zA-Z0-9_ -]+)", q)
    if m:
        col_guess = m.group(2).strip()
        for c in df.columns:
            if c.strip().lower() == col_guess:
                return [PlanStep(op="value_counts", column=c, n=20)]
        return [PlanStep(op="describe")]

    return [PlanStep(op="describe")]