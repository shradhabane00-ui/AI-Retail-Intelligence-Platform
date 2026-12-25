
"""
Canonical Retail Schema

Defines the standard fields used by the
AI-powered Retail Intelligence Platform.
"""

CANONICAL_RETAIL_SCHEMA = {

    "invoice_id": {
        "data_type": "string",
        "description": "Unique invoice or transaction identifier",
        "required": True,
        "nullable": False,
        "is_identifier": True,
        "mapping_allowed": True
    },

    "invoice_date": {
        "data_type": "datetime",
        "description": "Date and time of the transaction",
        "required": True,
        "nullable": False,
        "is_identifier": False,
        "mapping_allowed": True
    },

    "customer_id": {
        "data_type": "string",
        "description": "Unique customer identifier",
        "required": False,
        "nullable": True,
        "is_identifier": True,
        "mapping_allowed": True
    },

    "product_id": {
        "data_type": "string",
        "description": "Unique product or stock identifier",
        "required": False,
        "nullable": True,
        "is_identifier": True,
        "mapping_allowed": True
    },

    "product_description": {
        "data_type": "string",
        "description": "Name or description of the product",
        "required": False,
        "nullable": True,
        "is_identifier": False,
        "mapping_allowed": True
    },

    "quantity": {
        "data_type": "integer",
        "description": "Number of units sold",
        "required": True,
        "nullable": False,
        "is_identifier": False,
        "mapping_allowed": True
    },

    "unit_price": {
        "data_type": "decimal",
        "description": "Selling price per unit",
        "required": True,
        "nullable": False,
        "is_identifier": False,
        "mapping_allowed": True
    },

    "total_amount": {
        "data_type": "decimal",
        "description": "Total transaction amount",
        "required": False,
        "nullable": True,
        "is_identifier": False,
        "mapping_allowed": True
    },

    "country": {
        "data_type": "string",
        "description": "Country associated with the transaction",
        "required": False,
        "nullable": True,
        "is_identifier": False,
        "mapping_allowed": True
    },

    "region": {
        "data_type": "string",
        "description": "State, city or sales region",
        "required": False,
        "nullable": True,
        "is_identifier": False,
        "mapping_allowed": True
    },

    "currency": {
        "data_type": "string",
        "description": "Currency used for the transaction",
        "required": False,
        "nullable": True,
        "is_identifier": False,
        "mapping_allowed": True
    },

    "discount": {
        "data_type": "decimal",
        "description": "Discount applied to the transaction",
        "required": False,
        "nullable": True,
        "is_identifier": False,
        "mapping_allowed": True
    },

    "tax": {
        "data_type": "decimal",
        "description": "Tax amount associated with the transaction",
        "required": False,
        "nullable": True,
        "is_identifier": False,
        "mapping_allowed": True
    },

    "payment_method": {
        "data_type": "string",
        "description": "Method used for payment",
        "required": False,
        "nullable": True,
        "is_identifier": False,
        "mapping_allowed": True
    },

    "order_status": {
        "data_type": "string",
        "description": "Current status of the order",
        "required": False,
        "nullable": True,
        "is_identifier": False,
        "mapping_allowed": True
    }
}


def get_canonical_fields():
    """Return all standard retail field names."""
    return list(CANONICAL_RETAIL_SCHEMA.keys())


def get_field_details(field_name):
    """Return metadata for a specified canonical field."""
    return CANONICAL_RETAIL_SCHEMA.get(field_name)
