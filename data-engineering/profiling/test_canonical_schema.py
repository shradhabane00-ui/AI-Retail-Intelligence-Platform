
import os
import sys

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "../schema_detection")
    )
)

from canonical_schema import (
    get_canonical_fields,
    get_field_details
)

print("CANONICAL RETAIL SCHEMA TEST")

fields = get_canonical_fields()

assert len(fields) == 15

for field in fields:
    details = get_field_details(field)

    assert "data_type" in details
    assert "description" in details
    assert "required" in details
    assert "nullable" in details
    assert "is_identifier" in details
    assert "mapping_allowed" in details
    assert isinstance(details["mapping_allowed"], bool)

    print(
        field,
        "->",
        details["data_type"],
        "| Required:", details["required"],
        "| Nullable:", details["nullable"],
        "| Identifier:", details["is_identifier"],
        "| Mapping Allowed:", details["mapping_allowed"]
        
    )
print("\nAll metadata checks passed!")


