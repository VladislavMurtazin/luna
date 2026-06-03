from __future__ import annotations

from typing import Literal

from pydantic import BaseModel


class Money(BaseModel):
    amount: float
    currency: str | int


class PaymentHistoryItem(BaseModel):
    txnId: int | str
    date: str
    status: str
    type: Literal["IN", "OUT"]
    sum: Money


class PaymentHistoryResponse(BaseModel):
    data: list[PaymentHistoryItem]


class AccountBalance(BaseModel):
    amount: float
    currency: str | int


class AccountItem(BaseModel):
    alias: str
    hasBalance: bool
    currency: str | int
    balance: AccountBalance | None = None


class BalancesResponse(BaseModel):
    accounts: list[AccountItem]


class PaymentMethod(BaseModel):
    type: Literal["Account"]
    accountId: Literal["643"]


class TransactionState(BaseModel):
    code: str


class TransactionInfo(BaseModel):
    state: TransactionState


class PaymentResponse(BaseModel):
    id: str
    sum: Money
    paymentMethod: PaymentMethod
    transaction: TransactionInfo
