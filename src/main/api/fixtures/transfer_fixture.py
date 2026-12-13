import pytest
from src.main.api.models.deposit_account_request import DepositAccountRequest


# @pytest.fixture
# def transfer_request():
#     return TransferAccountRequest(
#         fromAccountId=0,
#         toAccountId=0,
#         amount=500
#     )

@pytest.fixture
def default_transfer_amount():
    """Сумма перевода по умолчанию для всех тестов"""
    return 500.0


@pytest.fixture
def perform_transfer(api_manager, funded_sender_account, receiver_account, default_transfer_amount):

    def _transfer(amount=None):
        # Если сумма не передана — берем из фикстуры default_transfer_amount
        transfer_amount = amount if amount is not None else default_transfer_amount

        return api_manager.user_steps.transfer_account(
            sender_account=funded_sender_account,
            receiver_account=receiver_account,
            amount=transfer_amount
        )

    return _transfer


@pytest.fixture
def funded_sender_account(api_manager, sender_user_request, deposit_amount):
    # Создаем счет
    account_response = api_manager.user_steps.create_account(sender_user_request)
    # Пополняем счет
    deposit_request = DepositAccountRequest(
        accountId=account_response.id,
        amount=deposit_amount
    )
    api_manager.user_steps.deposit_to_account(sender_user_request, deposit_request)

    return {
        "user": sender_user_request,
        "account_id": account_response.id,
        "initial_balance": deposit_amount
    }


@pytest.fixture
def receiver_account(api_manager, receiver_user_request):
    account_response = api_manager.user_steps.create_account(receiver_user_request)

    return {
        "user": receiver_user_request,
        "account_id": account_response.id,
        "initial_balance": 0
    }