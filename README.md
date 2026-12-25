# Marks List Helper

Validate and summarise student marks CSV files.

The helper catches duplicate roll numbers, blank marks, marks outside the allowed range, and non-numeric marks other than `AB` for absent students. It then prints a summary of the class results.

## Installation

```bash
pip install -e .
```

## CSV format

```csv
roll_number,obtained_marks
001,30
002,AB
003,45
004,27
```

## Usage

```bash
marks-list-helper examples/marks.csv --maximum 45
```

This prints the number of students, present and absent counts, and the highest, lowest, average and median marks among present students.

## Licence

MIT
