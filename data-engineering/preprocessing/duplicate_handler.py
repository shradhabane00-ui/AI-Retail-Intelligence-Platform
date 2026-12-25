
import pandas as pd


def detect_full_row_duplicates(df):
    """
    Detect completely duplicated rows.
    Keeps the first occurrence when identifying duplicates.
    """

    duplicate_mask = df.duplicated(keep="first")

    return {
        "total_rows": len(df),
        "duplicate_count": int(duplicate_mask.sum()),
        "unique_rows": int(len(df) - duplicate_mask.sum()),
        "duplicate_indices": df.index[duplicate_mask].tolist()
    }


def detect_key_duplicates(df, key_columns):
    """
    Detect duplicate records using selected business key columns.
    """

    if not key_columns:
        raise ValueError("At least one key column is required.")

    missing_columns = [
        column for column in key_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Columns not found: {missing_columns}"
        )

    duplicate_mask = df.duplicated(
        subset=key_columns,
        keep=False
    )

    duplicate_records = df.loc[duplicate_mask].copy()

    return {
        "key_columns": key_columns,
        "duplicate_count": int(
            df.duplicated(subset=key_columns, keep="first").sum()
        ),
        "duplicate_records": duplicate_records
    }


def remove_exact_duplicates(df, keep="first"):
    """
    Remove completely identical rows.
    Original DataFrame is not modified.
    """

    if keep not in ["first", "last"]:
        raise ValueError("keep must be 'first' or 'last'.")

    cleaned_df = df.drop_duplicates(keep=keep).copy()

    report = {
        "original_rows": len(df),
        "remaining_rows": len(cleaned_df),
        "removed_rows": len(df) - len(cleaned_df),
        "keep_strategy": keep
    }

    return cleaned_df, report


def analyze_key_duplicates(df, key_columns):
    """
    Analyze records sharing business keys.

    Identical records can be identified separately from
    records containing different non-key values.
    No records are deleted.
    """

    detection = detect_key_duplicates(df, key_columns)
    duplicate_records = detection["duplicate_records"]

    identical_groups = []
    conflicting_groups = []

    if not duplicate_records.empty:
        grouped = duplicate_records.groupby(
            key_columns,
            dropna=False,
            sort=False
        )

        for _, group in grouped:
            non_key_columns = [
                column for column in df.columns
                if column not in key_columns
            ]

            if group[non_key_columns].drop_duplicates().shape[0] == 1:
                identical_groups.append(group.copy())
            else:
                conflicting_groups.append(group.copy())

    return {
        "key_columns": key_columns,
        "identical_groups": identical_groups,
        "conflicting_groups": conflicting_groups,
        "identical_group_count": len(identical_groups),
        "conflicting_group_count": len(conflicting_groups)
    }


def generate_duplicate_review(df, key_columns):
    """
    Generate a review report for duplicate groups.
    No records are modified or deleted.
    """

    analysis = analyze_key_duplicates(df, key_columns)

    review_items = []
    group_number = 1

    for group in analysis["identical_groups"]:
        review_items.append({
            "group_id": f"DUP-{group_number:03d}",
            "duplicate_type": "Exact Duplicate",
            "row_indices": group.index.tolist(),
            "record_count": len(group),
            "available_actions": ["keep", "remove_duplicates"]
        })
        group_number += 1

    for group in analysis["conflicting_groups"]:
        review_items.append({
            "group_id": f"DUP-{group_number:03d}",
            "duplicate_type": "Possible Duplicate",
            "row_indices": group.index.tolist(),
            "record_count": len(group),
            "available_actions": ["keep", "manual_review"]
        })
        group_number += 1

    return review_items


def apply_duplicate_decisions(df, review_items, decisions):
    """
    Apply user-approved duplicate decisions.

    Exact duplicates can be removed after approval.
    Conflicting records are retained for manual review.

    Original DataFrame is never modified.
    """

    cleaned_df = df.copy()
    audit_log = []

    for item in review_items:
        group_id = item["group_id"]
        decision = decisions.get(group_id)

        if decision is None:
            audit_log.append({
                "group_id": group_id,
                "decision": "No Decision",
                "status": "Kept - Awaiting User Decision"
            })
            continue

        if decision not in item["available_actions"]:
            raise ValueError(
                f"Invalid decision '{decision}' for {group_id}"
            )

        if decision == "remove_duplicates":
            if item["duplicate_type"] != "Exact Duplicate":
                raise ValueError(
                    "Only exact duplicates can be removed automatically."
                )

            # Keep the first row and remove the remaining
            # rows from this exact duplicate group.
            indices_to_remove = item["row_indices"][1:]
            cleaned_df = cleaned_df.drop(
                index=indices_to_remove
            )

            status = "Approved - Exact Duplicates Removed"

        elif decision == "manual_review":
            status = "Flagged for Manual Review"

        else:
            status = "Kept by User"

        audit_log.append({
            "group_id": group_id,
            "decision": decision,
            "status": status
        })

    return cleaned_df, audit_log

