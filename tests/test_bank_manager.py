"""Tests for the Week 4 bank manager."""
import importlib.util
from pathlib import Path

import pytest

MODELS = Path(__file__).parents[1] / "week4(oops,bank_manager)" / "models.py"
spec = importlib.util.spec_from_file_location("bank_models", MODELS)
models = importlib.util.module_from_spec(spec)
spec.loader.exec_module(models)


@pytest.fixture
def bank():
    bank = models.Bank("Test Bank")
    alice = models.User("Alice", "alice@example.com")
    bob = models.User("Bob", "bob@example.com")
    bank.add_account(models.SavingsAccount("S1", alice, 100, 0.1))
    bank.add_account(models.CurrentAccount("C1", bob, 50, 25))
    return bank


def test_transfer_moves_money_and_records_both_sides(bank):
    bank.transfer_amount("S1", "C1", 40)
    sender, receiver = bank.search_account("S1"), bank.search_account("C1")
    assert (sender.balance, receiver.balance) == (60, 90)
    assert sender.transactions[0].transaction_type == "withdrawal"
    assert receiver.transactions[0].transaction_type == "deposit"


@pytest.mark.parametrize(
    ("sender", "receiver", "amount"),
    [("S1", "C1", 101), ("S1", "C1", 0), ("S1", "nope", 10), ("nope", "C1", 10)],
)
def test_invalid_transfer_changes_nothing(bank, sender, receiver, amount):
    with pytest.raises(ValueError):
        bank.transfer_amount(sender, receiver, amount)
    assert [account.balance for account in bank.accounts] == [100, 50]


def test_duplicate_account_is_rejected(bank):
    with pytest.raises(ValueError):
        bank.add_account(bank.accounts[0])


def test_interest_is_deposited(bank):
    account = bank.search_account("S1")
    account.apply_interest()
    assert account.balance == pytest.approx(110)


def test_json_round_trip_keeps_types_and_history(bank):
    bank.transfer_amount("S1", "C1", 40)
    restored = models.Bank.from_dict(bank.to_dict())
    assert restored.to_dict() == bank.to_dict()
    assert isinstance(restored.accounts[0], models.SavingsAccount)
