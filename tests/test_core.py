import io

import pytest

from marks_list_helper import parse_marks_csv, summarise


def parse(text, maximum=45):
    return parse_marks_csv(io.StringIO(text), maximum=maximum)


def test_summary_with_absent_student():
    rows = parse(
        "roll_number,obtained_marks\n001,30\n002,AB\n003,45\n004,27\n"
    )
    summary = summarise(rows)
    assert summary.students == 4
    assert summary.present == 3
    assert summary.absent == 1
    assert summary.highest == 45
    assert summary.lowest == 27
    assert summary.average == pytest.approx(34)
    assert summary.median == 30


def test_duplicate_roll_number_rejected():
    with pytest.raises(ValueError, match="duplicate"):
        parse("roll_number,obtained_marks\n001,30\n001,31\n")


def test_marks_above_maximum_rejected():
    with pytest.raises(ValueError, match="outside"):
        parse("roll_number,obtained_marks\n001,46\n")


def test_blank_marks_rejected():
    with pytest.raises(ValueError, match="blank"):
        parse("roll_number,obtained_marks\n001,\n")


def test_non_numeric_marks_rejected():
    with pytest.raises(ValueError, match="number or AB"):
        parse("roll_number,obtained_marks\n001,thirty\n")
