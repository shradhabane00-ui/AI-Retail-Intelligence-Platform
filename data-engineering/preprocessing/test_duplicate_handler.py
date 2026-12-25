
import pandas as pd

from duplicate_handler import (
    detect_full_row_duplicates,
    detect_key_duplicates,
    remove_exact_duplicates,
    analyze_key_duplicates,
    generate_duplicate_review,
    apply_duplicate_decisions
)


def sample_data():
    return pd.DataFrame({
        "Invoice ID": [
            "INV001", "INV001",
            "INV002", "INV002",
            "INV003"
        ],
        "Product": [
            "Laptop", "Laptop",
            "Mouse", "Keyboard",
            "Monitor"
        ],
        "Quantity": [1, 1, 2, 1, 1],
        "Price": [50000, 50000, 1000, 2000, 15000]
    })


def test_full_row_duplicate_detection():
    df = sample_data()

    result = detect_full_row_duplicates(df)

    assert result["duplicate_count"] == 1


def test_key_duplicate_detection():
    df = sample_data()

    result = detect_key_duplicates(
        df, ["Invoice ID"]
    )

    assert result["duplicate_count"] == 2
    assert len(result["duplicate_records"]) == 4


def test_exact_duplicate_removal():
    df = pd.DataFrame({
        "Product": ["Laptop", "Laptop", "Mouse"],
        "Quantity": [1, 1, 2]
    })

    cleaned, report = remove_exact_duplicates(df)

    assert len(cleaned) == 2
    assert report["removed_rows"] == 1


def test_duplicate_group_analysis():
    df = sample_data()

    result = analyze_key_duplicates(
        df, ["Invoice ID"]
    )

    assert result["identical_group_count"] == 1
    assert result["conflicting_group_count"] == 1


def test_user_review_workflow():
    df = sample_data()
    original = df.copy()

    review_items = generate_duplicate_review(
        df, ["Invoice ID"]
    )

    assert len(review_items) == 2

    decisions = {
        "DUP-001": "remove_duplicates",
        "DUP-002": "keep"
    }

    cleaned, audit_log = apply_duplicate_decisions(
        df, review_items, decisions
    )

    assert len(cleaned) == 4
    assert len(audit_log) == 2
    assert audit_log[0]["decision"] == "remove_duplicates"
    assert audit_log[1]["decision"] == "keep"

    pd.testing.assert_frame_equal(df, original)


def test_undecided_records_are_kept():
    df = sample_data()

    review_items = generate_duplicate_review(
        df, ["Invoice ID"]
    )

    cleaned, audit_log = apply_duplicate_decisions(
        df, review_items, {}
    )

    assert len(cleaned) == len(df)
    assert all(
        item["decision"] == "No Decision"
        for item in audit_log
    )


if __name__ == "__main__":
    test_full_row_duplicate_detection()
    test_key_duplicate_detection()
    test_exact_duplicate_removal()
    test_duplicate_group_analysis()
    test_user_review_workflow()
    test_undecided_records_are_kept()

    print("All duplicate handling tests passed!")
