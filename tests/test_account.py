import pytest

from student_account import BankAccount


def test_deposit_increases_balance():
    account = BankAccount("Alice", 100)

    assert account.deposit(50) == 150
    assert account.balance == 150
    assert account.transaction_count == 1


def test_init_rejects_empty_owner():
    with pytest.raises(ValueError, match="Owner name cannot be empty"):
        BankAccount("  ")


def test_init_rejects_negative_opening_balance():
    with pytest.raises(ValueError, match="Opening balance cannot be negative"):
        BankAccount("Bob", -10)


def test_deposit_rejects_nonpositive_amount():
    account = BankAccount("Carol", 100)

    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        account.deposit(0)

    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        account.deposit(-25)


def test_withdraw_decreases_balance():
    account = BankAccount("Dave", 200)

    assert account.withdraw(50) == 150
    assert account.balance == 150
    assert account.transaction_count == 1


def test_withdraw_rejects_insufficient_funds():
    account = BankAccount("Eve", 50)

    with pytest.raises(ValueError, match="Insufficient funds"):
        account.withdraw(100)


def test_withdraw_rejects_nonpositive_amount():
    account = BankAccount("Nora", 100)

    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        account.withdraw(0)

    with pytest.raises(ValueError, match="Amount must be greater than zero"):
        account.withdraw(-10)


def test_transfer_rejects_insufficient_funds():
    source = BankAccount("Olive", 30)
    target = BankAccount("Peter", 20)

    with pytest.raises(ValueError, match="Insufficient funds"):
        source.transfer_to(target, 50)

    assert source.balance == 30
    assert target.balance == 20
    assert source.transaction_count == 0
    assert target.transaction_count == 0


def test_transfer_to_other_account():
    source = BankAccount("Frank", 300)
    target = BankAccount("Grace", 50)

    assert source.transfer_to(target, 100) == 200
    assert source.balance == 200
    assert target.balance == 150
    assert source.transaction_count == 1
    assert target.transaction_count == 1


def test_transfer_to_non_account_raises_type_error():
    account = BankAccount("Heidi", 100)

    with pytest.raises(TypeError, match="Target must be a BankAccount"):
        account.transfer_to(object(), 10)


def test_monthly_interest_adds_interest():
    account = BankAccount("Ivy", 1200)

    interest = account.monthly_interest(0.06)

    assert interest == pytest.approx(6.0)
    assert account.balance == pytest.approx(1206.0)
    assert account.transaction_count == 1


def test_monthly_interest_rejects_negative_rate():
    account = BankAccount("Jack", 1000)

    with pytest.raises(ValueError, match="Annual rate cannot be negative"):
        account.monthly_interest(-0.01)


def test_statement_no_transactions():
    account = BankAccount("Kim", 25)
    statement = account.statement()

    assert "Owner: Kim" in statement
    assert "Balance: 25.00" in statement
    assert "Transactions: 0" in statement
    assert "No transactions." in statement


def test_statement_with_transactions_includes_count():
    account = BankAccount("Leo", 50)
    account.deposit(25)
    account.withdraw(10)

    statement = account.statement()

    assert "Owner: Leo" in statement
    assert "Balance: 65.00" in statement
    assert "Transactions: 2" in statement
    assert "No transactions." not in statement
