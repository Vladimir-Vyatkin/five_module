import pytest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.generators.random_generator import random_deposit_amount


# @pytest.fixture
# def deposit_request_factory():
#     def _create_deposit_request(account_id, amount):
#         return DepositAccountRequest(
#             accountId=account_id,
#             amount=amount
#         )
#     return _create_deposit_request


@pytest.fixture
def deposit_amount():
    return random_deposit_amount()

@pytest.fixture
def deposit_request(deposit_amount):
    return DepositAccountRequest(
        accountId=0,
        amount=deposit_amount
    )

