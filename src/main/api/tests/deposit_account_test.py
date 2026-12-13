import pytest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.requests.create_account_requester import CreateAccountRequester
from src.main.api.requests.create_user_requester import CreateUserRequester
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.requests.deposit_account_requester import DepositAccountRequester

# user = ("Max11")
@pytest.mark.api
class TestDepositAccount:
    def test_deposit_account_valid(self, api_manager, create_user_request):
        api_manager.user_steps.deposit_to_account(
            create_user_request=create_user_request,
        )


    def test_deposit_account_invalid(self, api_manager, create_user_request):
        response = api_manager.user_steps.deposit_to_account_invalid(
            create_user_request=create_user_request,
        )

        assert response.json().get("error") == "Amount must be between 1000 and 9000"








    # def test_deposit_account_invalid(self):
    #     create_user_request = CreateUserRequest(username=f"{user}", password="Pas!sw0rd", role="ROLE_USER")
    #
    #     response = CreateUserRequester(  # Создаём пользователя
    #         request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
    #         response_spec=ResponseSpecs.request_ok()
    #     ).post(create_user_request)
    #
    #     assert create_user_request.username == response.username
    #     assert create_user_request.role == response.role
    #
    #     response = CreateAccountRequester(  # Создаём счёт
    #         request_spec=RequestSpecs.auth_headers(username=f"{user}", password="Pas!sw0rd"),
    #         response_spec=ResponseSpecs.request_created()
    #     ).post()
    #
    #     assert response.balance == 0
    #     id = response.id
    #
    #     deposit_account_request = DepositAccountRequest(accountId=id, amount=999)  # Пополняем счёт
    #
    #     response = DepositAccountRequester(
    #         request_spec=RequestSpecs.auth_headers(username=f"{user}", password="Pas!sw0rd"),
    #         response_spec=ResponseSpecs.request_bad()
    #     ).post(deposit_account_request)
    #
    #     assert response.status_code == 400
    #     assert response.json().get("error") == "Amount must be between 1000 and 9000"
