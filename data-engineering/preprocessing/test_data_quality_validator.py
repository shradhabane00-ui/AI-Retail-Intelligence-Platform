
import pandas as pd

from data_quality_validator import (
    validate_required_columns,
    validate_missing_threshold,
    validate_data_types,
    validate_numeric_ranges,
    validate_duplicates,
    validate_custom_rule,
    generate_quality_report
)


def sample_data():
    return pd.DataFrame({
        "Customer ID": pd.Series(
            ["C001", "C002", "C003"], dtype="string"
        ),
        "Quantity": pd.Series(
            [10, 20, 30], dtype="Int64"
        ),
        "Price": pd.Series(
            [100.50, 200.00, 300.50], dtype="Float64"
        ),
        "Country": ["India", "UK", "USA"]
    })


def test_required_columns():
    df = sample_data()

    result = validate_required_columns(
        df, ["Customer ID", "Quantity", "Invoice ID"]
    )

    assert result["status"] == "FAIL"
    assert "Invoice ID" in result["missing_columns"]


def test_missing_threshold():
    df = pd.DataFrame({
        "Quantity": [10, None, 30, None]
    })

    result = validate_missing_threshold(
        df, threshold=25
    )

    assert result["status"] == "FAIL"


def test_data_types():
    df = sample_data()

    result = validate_data_types(
        df,
        {
            "Customer ID": "string",
            "Quantity": "integer",
            "Price": "float",
            "Country": "string"
        }
    )

    assert result["status"] == "PASS"


def test_numeric_ranges():
    df = sample_data()

    result = validate_numeric_ranges(
        df,
        {
            "Quantity": {"min": 1, "max": 100},
            "Price": {"min": 0, "max": 1000}
        }
    )

    assert result["status"] == "PASS"


def test_duplicate_validation():
    df = pd.DataFrame({
        "Invoice ID": ["INV001", "INV001", "INV002"],
        "Product": ["Laptop", "Laptop", "Mouse"]
    })

    result = validate_duplicates(
        df, ["Invoice ID", "Product"]
    )

    assert result["status"] == "FAIL"
    assert result["duplicate_count"] == 1


def test_custom_rule():
    df = sample_data()

    result = validate_custom_rule(
        df,
        "Quantity",
        lambda series: series > 0
    )

    assert result["status"] == "PASS"
    assert result["failed_count"] == 0


def test_quality_report():
    results = [
        {"check": "Check 1", "status": "PASS"},
        {"check": "Check 2", "status": "FAIL"},
        {"check": "Check 3", "status": "PASS"}
    ]

    report = generate_quality_report(results)

    assert report["overall_status"] == "FAIL"
    assert report["total_checks"] == 3
    assert report["passed_checks"] == 2
    assert report["failed_checks"] == 1


if __name__ == "__main__":
    test_required_columns()
    test_missing_threshold()
    test_data_types()
    test_numeric_ranges()
    test_duplicate_validation()
    test_custom_rule()
    test_quality_report()

    print("All data quality validation tests passed!")
