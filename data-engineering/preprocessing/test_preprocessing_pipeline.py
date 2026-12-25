
import pandas as pd

from preprocessing_pipeline import run_preprocessing


def test_complete_preprocessing_pipeline():

    df = pd.DataFrame({
        "Invoice ID": [
            "INV001", "INV001", "INV002", "INV003"
        ],
        "Product": [
            " Laptop ", " Laptop ", " Mouse ", " Keyboard "
        ],
        "Quantity": [
            "2", "2", "3", "4"
        ],
        "Price": [
            "1,500.50", "1,500.50", "200.00", "300.00"
        ],
        "InvoiceDate": [
            "2026-12-20",
            "2026-12-20",
            "2026-12-21",
            "2026-12-22"
        ],
        "Country": [
            " india ", " india ", " uk ", " india "
        ]
    })

    original = df.copy()

    config = {
        "data_types": {
            "Quantity": "integer"
        },

        "date_columns": {
            "InvoiceDate": {
                "dayfirst": False
            }
        },

        "numeric_columns": {
            "Price": {
                "decimal_separator": ".",
                "thousands_separator": ","
            }
        },

        "text_cleaning": {
            "Product": {
                "strip_spaces": True
            },
            "Country": {
                "strip_spaces": True,
                "uppercase": True
            }
        },

        "missing_strategies": {},

        "duplicate_key_columns": [
            "Invoice ID", "Product"
        ],

        "duplicate_decisions": {
            "DUP-001": "remove_duplicates"
        },

        "required_columns": [
            "Invoice ID",
            "Product",
            "Quantity",
            "Price",
            "InvoiceDate",
            "Country"
        ],

        "missing_threshold": 0,

        "expected_types": {
            "Quantity": "integer",
            "Price": "float",
            "InvoiceDate": "datetime",
            "Country": "string"
        },

        "numeric_ranges": {
            "Quantity": {"min": 1},
            "Price": {"min": 0}
        },

        "validate_duplicates": True,

        "validation_key_columns": [
            "Invoice ID", "Product"
        ]
    }

    cleaned, report = run_preprocessing(df, config)

    # Check duplicate removal
    assert len(cleaned) == 3

    # Check data types
    assert str(cleaned["Quantity"].dtype) == "Int64"
    assert str(cleaned["Price"].dtype) == "Float64"
    assert pd.api.types.is_datetime64_any_dtype(
        cleaned["InvoiceDate"]
    )

    # Check text cleaning
    assert cleaned["Country"].tolist() == [
        "INDIA", "UK", "INDIA"
    ]

    assert cleaned["Product"].tolist() == [
        "Laptop", "Mouse", "Keyboard"
    ]

    # Check quality validation
    assert report["quality"]["overall_status"] == "PASS"

    # Check row summary
    assert report["row_summary"]["original_rows"] == 4
    assert report["row_summary"]["final_rows"] == 3
    assert report["row_summary"]["rows_removed"] == 1

    # Check original data preservation
    pd.testing.assert_frame_equal(df, original)


if __name__ == "__main__":
    test_complete_preprocessing_pipeline()

    print("Complete preprocessing pipeline test passed!")
