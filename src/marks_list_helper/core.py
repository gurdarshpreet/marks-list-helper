"""Validate and summarise student marks CSV files."""

from __future__ import annotations

import csv
import statistics
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, TextIO, Union


@dataclass(frozen=True)
class MarkRow:
    roll_number: str
    marks: float | None  # None means absent (AB)

    @property
    def absent(self) -> bool:
        return self.marks is None


@dataclass(frozen=True)
class MarksSummary:
    students: int
    present: int
    absent: int
    highest: float | None
    lowest: float | None
    average: float | None
    median: float | None


def parse_marks_csv(source: Union[str, Path, TextIO], maximum: float) -> list[MarkRow]:
    """Read and validate marks from a CSV file or text stream.

    The CSV must have roll_number and obtained_marks columns. Use AB for
    absent students. Duplicate roll numbers, blank marks, non-numeric marks
    and marks outside 0..maximum raise ValueError.
    """
    if maximum <= 0:
        raise ValueError("maximum must be greater than zero")
    if isinstance(source, (str, Path)):
        with Path(source).open(newline="", encoding="utf-8") as handle:
            return _parse(handle, maximum)
    return _parse(source, maximum)


def _parse(handle: TextIO, maximum: float) -> list[MarkRow]:
    reader = csv.DictReader(handle)
    if reader.fieldnames is None:
        raise ValueError("CSV file is empty")
    fields = {name.strip() for name in reader.fieldnames if name}
    if not {"roll_number", "obtained_marks"}.issubset(fields):
        raise ValueError("CSV must have roll_number and obtained_marks columns")
    rows: list[MarkRow] = []
    seen: set[str] = set()
    for line_number, record in enumerate(reader, start=2):
        roll = (record.get("roll_number") or "").strip()
        raw = (record.get("obtained_marks") or "").strip()
        if not roll and not raw:
            continue
        if not roll:
            raise ValueError(f"Line {line_number}: roll number is blank")
        if roll in seen:
            raise ValueError(f"Line {line_number}: duplicate roll number {roll}")
        seen.add(roll)
        if not raw:
            raise ValueError(f"Line {line_number}: marks are blank for roll number {roll}")
        if raw.upper() == "AB":
            rows.append(MarkRow(roll, None))
            continue
        try:
            marks = float(raw)
        except ValueError:
            raise ValueError(
                f"Line {line_number}: marks must be a number or AB for roll number {roll}"
            ) from None
        if not 0 <= marks <= maximum:
            raise ValueError(
                f"Line {line_number}: marks {marks:g} are outside 0 to {maximum:g} "
                f"for roll number {roll}"
            )
        rows.append(MarkRow(roll, marks))
    if not rows:
        raise ValueError("CSV contains no student rows")
    return rows


def summarise(rows: Iterable[MarkRow]) -> MarksSummary:
    rows = list(rows)
    present_marks = [row.marks for row in rows if row.marks is not None]
    return MarksSummary(
        students=len(rows),
        present=len(present_marks),
        absent=len(rows) - len(present_marks),
        highest=max(present_marks) if present_marks else None,
        lowest=min(present_marks) if present_marks else None,
        average=statistics.fmean(present_marks) if present_marks else None,
        median=statistics.median(present_marks) if present_marks else None,
    )
