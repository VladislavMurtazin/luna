from __future__ import annotations

import time


class PaymentPayloadFactory:
    @staticmethod
    def wallet_payment(target_wallet: str, amount: float = 1.0, payment_id: str | None = None) -> dict:
        resolved_payment_id = payment_id or str(int(time.time() * 1000))
        return {
            "id": resolved_payment_id,
            "sum": {"amount": amount, "currency": "643"},
            "paymentMethod": {"type": "Account", "accountId": "643"},
            "comment": "AQA test payment",
            "fields": {"account": f"+{target_wallet}"},
        }
