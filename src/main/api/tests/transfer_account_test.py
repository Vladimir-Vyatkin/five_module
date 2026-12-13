import pytest


@pytest.mark.api
class TestTransferAccount:
    def test_transfer_account_valid(self, perform_transfer):
        response = perform_transfer()

    def test_transfer_account_invalid(self, funded_sender_account, receiver_account, api_manager):
        response = api_manager.user_steps.transfer_account(funded_sender_account, receiver_account, 10000, expect_success=False)



# import requests
# from src.main.api.models.create_user_request import CreateUserRequest
# from src.main.api.models.deposit_account_request import DepositAccountRequest
# from src.main.api.models.transfer_account_request import TransferAccountRequest
# from src.main.api.specs.request_specs import RequestSpecs
# from src.main.api.specs.response_specs import ResponseSpecs
# from src.main.api.requests.create_user_requester import CreateUserRequester
# from src.main.api.requests.create_account_requester import CreateAccountRequester
# from src.main.api.requests.deposit_account_requester import DepositAccountRequester
# from src.main.api.requests.transfer_account_requester import TransferAccountRequester
# from src.main.api.requests.login_user_requester import LoginUserRequest
# from src.main.api.models.create_account_response import CreateAccountResponse
#
#
#
# user_1 = "Max226"
# user_2 = "Max227"
#
# class TestTransferAccount:
#     def test_transfer_account_valid(self):
#         create_user_request = CreateUserRequest(username=f"{user_1}", password="Pas!sw0rd", role="ROLE_USER")
#
#         response = CreateUserRequester(                                  # Создаём пользователя 1
#             request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
#             response_spec=ResponseSpecs.request_ok()
#         ).post(create_user_request)
#
#         assert create_user_request.username == response.username
#         assert create_user_request.role == response.role
#
#
#         response = CreateAccountRequester(                              # Создаём счёт 1
#             request_spec=RequestSpecs.auth_headers(username=f"{user_1}", password="Pas!sw0rd"),
#             response_spec=ResponseSpecs.request_created()
#         ).post()
#
#         assert response.balance == 0
#         id_1 = response.id
#
#         deposit_account_request = DepositAccountRequest(accountId=id_1, amount=1100)  # Пополняем счёт 1
#
#         response = DepositAccountRequester(
#             request_spec=RequestSpecs.auth_headers(username=f"{user_1}", password="Pas!sw0rd"),
#             response_spec=ResponseSpecs.request_ok()
#         ).post(deposit_account_request)
#
#         assert response.balance == 1100
#         assert response.id == id_1
#
#
#
#         create_user_request = CreateUserRequest(username=f"{user_2}", password="Pas!sw0rd", role="ROLE_USER")
#
#         response = CreateUserRequester(  # Создаём пользователя 2
#             request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
#             response_spec=ResponseSpecs.request_ok()
#         ).post(create_user_request)
#
#         assert create_user_request.username == response.username
#         assert create_user_request.role == response.role
#
#         response = CreateAccountRequester(  # Создаём счёт 2
#             request_spec=RequestSpecs.auth_headers(username=f"{user_2}", password="Pas!sw0rd"),
#             response_spec=ResponseSpecs.request_created()
#         ).post()
#
#         assert response.balance == 0
#         id_2 = response.id
#
#
#         transfer_account_request = TransferAccountRequest(fromAccountId=id_1, toAccountId=id_2, amount=600)  # Переводим со счёта 1 на счёт 2
#
#         response = TransferAccountRequester(
#             request_spec=RequestSpecs.auth_headers(username=f"{user_1}", password="Pas!sw0rd"),
#             response_spec=ResponseSpecs.request_ok()
#         ).post(transfer_account_request)
#
#         assert response.fromAccountIdBalance == 500
#
#
#
#
#
#     def test_transfer_account_invalid(self):
#         login_admin_request = LoginUserRequest(username="admin", password="123456")
#         response = requests.post(  # Логинимся как админ
#             url='http://localhost:4111/api/auth/token/login',
#             json=login_admin_request.model_dump(),
#             headers={
#                 'accept': 'application/json',
#                 'Content-Type': 'application/json'
#             }
#         )
#
#         assert response.status_code == 200
#         token_admin = response.json().get("token")
#
#         create_user_request = CreateUserRequest(username=f"{user_1}", password="Pas!sw0rd", role="ROLE_USER")
#         response_1 = requests.post(  # Создаём пользователя 1
#             url="http://localhost:4111/api/admin/create",
#             json=create_user_request.model_dump(),
#             headers={
#                 'Content-Type': 'application/json',
#                 'Authorization': f'Bearer {token_admin}'
#             }
#         )
#
#         assert response_1.status_code == 200
#
#         create_user_request = CreateUserRequest(username=f"{user_2}", password="Pas!sw0rd", role="ROLE_USER")
#         response_2 = requests.post(  # Создаём пользователя 2
#             url="http://localhost:4111/api/admin/create",
#             json=create_user_request.model_dump(),
#             headers={
#                 'Content-Type': 'application/json',
#                 'Authorization': f'Bearer {token_admin}'
#             }
#         )
#
#         assert response_2.status_code == 200
#
#
#         login_user_request = LoginUserRequest(username=f"{user_1}", password="Pas!sw0rd")
#         response_1 = requests.post(  # Логинимся как пользователь 1
#             url="http://localhost:4111/api/auth/token/login",
#             json=login_user_request.model_dump(),
#             headers={
#                 'Content-Type': 'application/json',
#                 'accept': f'application/json'
#             }
#         )
#
#         assert response_1.status_code == 200
#         token_1 = response_1.json().get("token")
#
#         login_user_request = LoginUserRequest(username=f"{user_2}", password="Pas!sw0rd")
#         response_2 = requests.post(  # Логинимся как пользователь 2
#             url="http://localhost:4111/api/auth/token/login",
#             json=login_user_request.model_dump(),
#             headers={
#                 'Content-Type': 'application/json',
#                 'accept': f'application/json'
#             }
#         )
#
#         assert response_2.status_code == 200
#         token_2 = response_2.json().get("token")
#
#
#
#         response_1 = requests.post(  # Создаём счёт 1
#             url="http://localhost:4111/api/account/create",
#             headers={
#                 'accept': 'application/json',
#                 'Authorization': f'Bearer {token_1}'
#             }
#         )
#
#         assert response_1.status_code == 201
#         create_account_response_1 = CreateAccountResponse(**response_1.json())
#         assert create_account_response_1.balance == 0
#         id_1 = create_account_response_1.id
#
#
#
#         response_2 = requests.post(  # Создаём счёт 2
#             url="http://localhost:4111/api/account/create",
#             headers={
#                 'accept': 'application/json',
#                 'Authorization': f'Bearer {token_2}'
#             }
#         )
#
#         assert response_2.status_code == 201
#         create_account_response_2 = CreateAccountResponse(**response_2.json())
#         assert create_account_response_2.balance == 0
#         id_2 = create_account_response_2.id
#
#         deposit_account_request = DepositAccountRequest(accountId=id_1, amount=1100)
#         response = requests.post(  # Пополняем счёт 1
#             url="http://localhost:4111/api/account/deposit",
#             json=deposit_account_request.model_dump(),
#             headers={
#                 'Content-Type': 'application/json',
#                 'Accept': 'application/json',
#                 'Authorization': f'Bearer {token_1}'
#             }
#         )
#
#         assert response.status_code == 200
#         assert response.json().get("balance") == 1100
#         assert response.json().get("id") == id_1
#         balance_1 = response.json().get("balance")
#
#
#
#         transfer_amount = 5000
#         transfer_amount_request = TransferAccountRequest(fromAccountId=id_1, toAccountId=id_2, amount=transfer_amount)
#         response = requests.post(
#             url="http://localhost:4111/api/account/transfer",
#             json=transfer_amount_request.model_dump(),
#             headers={
#                 'Content-Type': 'application/json',
#                 'Accept': 'application/json',
#                 'Authorization': f'Bearer {token_1}'
#             }
#         )
#
#         assert response.status_code == 422
#         assert response.json().get("error") == f"Insufficient funds. Current balance: {balance_1:.2f}, required: {transfer_amount:.2f}"
