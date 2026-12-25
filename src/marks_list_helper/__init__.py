"""Validate and summarise student marks CSV files."""

from .core import MarkRow, MarksSummary, parse_marks_csv, summarise

__version__ = "0.1.0"

__all__ = [
    "MarkRow",
    "MarksSummary",
    "__version__",
    "parse_marks_csv",
    "summarise",
]
