from __future__ import annotations

PAYMENT_HISTORY_SCHEMA = {
    "type": "object",
    "required": ["data"],
    "additionalProperties": True,
    "properties": {
        "data": {
            "type": "array",
            "items": {
                "type": "object",
                "required": ["txnId", "date", "status", "type", "sum"],
                "additionalProperties": True,
                "properties": {
                    "txnId": {"type": ["integer", "string"]},
                    "date": {"type": "string", "format": "date-time"},
                    "status": {"type": "string", "enum": ["SUCCESS", "WAITING", "ERROR"]},
                    "type": {"type": "string", "enum": ["IN", "OUT"]},
                    "sum": {
                        "type": "object",
                        "required": ["amount", "currency"],
                        "additionalProperties": True,
                        "properties": {
                            "amount": {"type": ["number", "integer"]},
                            "currency": {"type": ["number", "integer", "string"]},
                        },
                    },
                },
            },
        }
    },
}

BALANCES_SCHEMA = {
    "type": "object",
    "required": ["accounts"],
    "additionalProperties": True,
    "properties": {
        "accounts": {
            "type": "array",
            "items": {
                "type": "object",
                "required": ["alias", "hasBalance", "currency"],
                "additionalProperties": True,
                "properties": {
                    "alias": {"type": "string"},
                    "hasBalance": {"type": "boolean"},
                    "currency": {"type": ["number", "integer", "string"]},
                    "balance": {
                        "type": ["object", "null"],
                        "additionalProperties": True,
                        "properties": {
                            "amount": {"type": ["number", "integer"]},
                            "currency": {"type": ["number", "integer", "string"]},
                        },
                    },
                },
            },
        }
    },
}

CREATE_PAYMENT_SCHEMA = {
    "type": "object",
    "required": ["id", "sum", "paymentMethod", "transaction"],
    "additionalProperties": True,
    "properties": {
        "id": {"type": "string"},
        "sum": {
            "type": "object",
            "required": ["amount", "currency"],
            "additionalProperties": True,
            "properties": {
                "amount": {"type": ["number", "integer"]},
                "currency": {"type": ["string", "number", "integer"], "enum": ["643", 643]},
            },
        },
        "paymentMethod": {
            "type": "object",
            "required": ["type", "accountId"],
            "additionalProperties": True,
            "properties": {
                "type": {"type": "string", "enum": ["Account"]},
                "accountId": {"type": "string", "enum": ["643"]},
            },
        },
        "transaction": {
            "type": "object",
            "required": ["state"],
            "additionalProperties": True,
            "properties": {
                "state": {
                    "type": "object",
                    "required": ["code"],
                    "additionalProperties": True,
                    "properties": {"code": {"type": "string"}},
                }
            },
        },
    },
}
