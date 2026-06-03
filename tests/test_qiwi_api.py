from __future__ import annotations

import pytest
import allure

from src.core.status_codes import CREATE_PAYMENT_STATUSES, EXECUTE_PAYMENT_STATUSES, HEALTH_CHECK_STATUSES
from src.schemas import (
    assert_balance_contract_and_positive,
    assert_create_payment_contract,
    assert_execute_payment_contract,
    assert_payment_history_contract,
)


@pytest.mark.smoke
@allure.epic("QIWI Personal API")
@allure.feature("Service health")
@allure.story("Service availability")
def test_service_availability_via_payment_history_contract(qiwi_client):
    """
    Service availability strategy:
    1) hit stable endpoint "payment history";
    2) verify status code is one of expected operational responses;
    3) validate JSON contract shape from documentation.
    """
    status, payload = qiwi_client.get_payment_history(rows=10)
    assert status in HEALTH_CHECK_STATUSES, f"Unexpected status code: {status}. Body: {payload}"
    if status == 200:
        assert_payment_history_contract(payload)


@pytest.mark.regression
@allure.epic("QIWI Personal API")
@allure.feature("Funding sources")
@allure.story("Balance is always positive")
def test_balance_is_always_positive(qiwi_client):
    status, payload = qiwi_client.get_balances()
    assert status in HEALTH_CHECK_STATUSES, f"Unexpected status code: {status}. Body: {payload}"
    if status == 200:
        assert_balance_contract_and_positive(payload)


@pytest.mark.regression
@allure.epic("QIWI Personal API")
@allure.feature("Payments")
@allure.story("Create payment for 1 RUB")
def test_create_payment_for_one_ruble(qiwi_client):
    status, payload, payment_id = qiwi_client.create_wallet_payment(amount=1.0, term="99")
    assert status in CREATE_PAYMENT_STATUSES, (
        f"Unexpected status code on create payment: {status}. Body: {payload}"
    )
    if status in (200, 201):
        assert_create_payment_contract(payload, payment_id)
        payment_sum = float(payload["sum"]["amount"])
        assert payment_sum == pytest.approx(1.0), f"Expected amount=1.0, got {payment_sum}"


@pytest.mark.regression
@allure.epic("QIWI Personal API")
@allure.feature("Payments")
@allure.story("Execute created payment")
def test_execute_created_payment(qiwi_client):
    create_status, create_payload, payment_id = qiwi_client.create_wallet_payment(amount=1.0, term="99")
    assert create_status in CREATE_PAYMENT_STATUSES, (
        f"Unexpected status code during create phase: {create_status}. Body: {create_payload}"
    )
    if create_status in (200, 201):
        exec_status, exec_payload = qiwi_client.execute_payment(payment_id=payment_id, amount=1.0, term="99")
        assert exec_status in EXECUTE_PAYMENT_STATUSES, (
            f"Unexpected status code during execute phase: {exec_status}. Body: {exec_payload}"
        )
        if exec_status in (200, 201):
            assert_execute_payment_contract(exec_payload, payment_id)
