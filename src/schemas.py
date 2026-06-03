from __future__ import annotations

from typing import Any

from src.contracts.schemas import BALANCES_SCHEMA, CREATE_PAYMENT_SCHEMA, PAYMENT_HISTORY_SCHEMA
from src.contracts.validator import validate_schema
from src.models.api_models import BalancesResponse, PaymentHistoryResponse, PaymentResponse


def assert_payment_history_contract(payload: dict[str, Any]) -> None:
    validate_schema(payload, PAYMENT_HISTORY_SCHEMA, "payment_history")
    parsed = PaymentHistoryResponse.model_validate(payload)

    if parsed.data:
        assert parsed.data[0].sum.amount >= 0, "Transaction amount must be >= 0"


def assert_balance_contract_and_positive(payload: dict[str, Any]) -> None:
    validate_schema(payload, BALANCES_SCHEMA, "balances")
    parsed = BalancesResponse.model_validate(payload)

    positive_balances: list[float] = []
    for account in parsed.accounts:
        if account.hasBalance and account.balance is not None:
            positive_balances.append(float(account.balance.amount))

    assert positive_balances, "No real balances found in response"
    assert max(positive_balances) > 0, "All real balances are <= 0"


def assert_create_payment_contract(payload: dict[str, Any], expected_id: str) -> None:
    validate_schema(payload, CREATE_PAYMENT_SCHEMA, "create_payment")
    parsed = PaymentResponse.model_validate(payload)
    assert parsed.id == expected_id, "Payment id mismatch"


def assert_execute_payment_contract(payload: dict[str, Any], expected_payment_id: str) -> None:
    validate_schema(payload, CREATE_PAYMENT_SCHEMA, "execute_payment")
    parsed = PaymentResponse.model_validate(payload)
    assert parsed.id == expected_payment_id, "Executed payment id mismatch"
