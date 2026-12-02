from datetime import date
import pytest
from seasons import calculate_minutes, format_minutes_in_words, parse_date


def test_parse_date_valid():
    assert parse_date("2000-01-01") == date(2000, 1, 1)


@pytest.mark.parametrize("bad", ["2000/01/01", "01-01-2000", "2000-13-01", "not-a-date", ""])
def test_parse_date_invalid(bad):
    with pytest.raises(SystemExit):
        parse_date(bad)


def test_calculate_minutes():
    assert calculate_minutes(date(2023, 3, 1), date(2024, 3, 1)) == 366 * 1440
    assert calculate_minutes(date(2022, 3, 1), date(2023, 3, 1)) == 365 * 1440


def test_format_minutes_in_words():
    assert format_minutes_in_words(525600) == "Five hundred twenty-five thousand, six hundred minutes"
    assert format_minutes_in_words(1051200) == "One million, fifty-one thousand, two hundred minutes"
