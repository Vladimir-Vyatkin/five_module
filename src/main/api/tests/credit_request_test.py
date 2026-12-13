import pytest


class TestCreditRequest:
    def test_credit_request(self, api_manager, credit_user_request):
        api_manager.user_steps.credit_request(
            create_user_request=credit_user_request,
        )


    def test_credit_request_invalid(self, api_manager, credit_user_request):
        response = api_manager.user_steps.credit_request_invalid_amount(
            create_user_request=credit_user_request,
        )

        assert response.json().get("error") == "Amount must be between 5000 and 15000"











# import requests
# from src.main.api.models.create_account_response import CreateAccountResponse
# from src.main.api.models.create_user_request import CreateUserRequest
# from src.main.api.models.credit_request_request import CreditRequestRequest
# from src.main.api.models.login_user_request import LoginUserRequest
# from src.main.api.requests.create_user_requester import CreateUserRequester
# from src.main.api.specs.response_specs import ResponseSpecs
# from src.main.api.specs.request_specs import RequestSpecs
# from src.main.api.requests.create_account_requester import CreateAccountRequester
# from src.main.api.requests.credit_request_requester import CreditRequestRequester
#
#
#
# user = "Max03"
# class TestCreditRequest:
#     def test_create_account(self):
#         create_user_request = CreateUserRequest(username=f"{user}", password="Pas!sw0rd", role="ROLE_CREDIT_SECRET")
#
#         CreateUserRequester(
#             request_spec=RequestSpecs.auth_headers(username="admin", password="123456"),
#             response_spec=ResponseSpecs.request_ok()
#         ).post(create_user_request)
#
#         response = CreateAccountRequester(
#             request_spec=RequestSpecs.auth_headers(username=f"{user}", password="Pas!sw0rd"),
#             response_spec=ResponseSpecs.request_created()
#         ).post()
#
#         assert response.balance == 0
#         id = response.id
#
#         credit_request_request = CreditRequestRequest(accountId=id, amount=6000, termMonths=12)
#
#         response = CreditRequestRequester(
#             request_spec=RequestSpecs.auth_headers(username=f"{user}", password="Pas!sw0rd"),
#             response_spec=ResponseSpecs.request_created()
#         ).post(credit_request_request)
#
#
#
#     def test_credit_request_invalid(self):
#         login_user_request = LoginUserRequest(username="admin", password="123456")
#         response = requests.post(  # Логинимся как админ
#             url='http://localhost:4111/api/auth/token/login',
#             json=login_user_request.model_dump(),
#             headers={
#                 'accept': 'application/json',
#                 'Content-Type': 'application/json'
#             }
#         )
#
#         assert response.status_code == 200
#         token = response.json().get("token")
#
#         create_user_request = CreateUserRequest(username=f"{user}", password="Pas!sw0rd", role="ROLE_CREDIT_SECRET")
#         response = requests.post(  # Создаём пользователя
#             url="http://localhost:4111/api/admin/create",
#             json=create_user_request.model_dump(),
#             headers={
#                 'Content-Type': 'application/json',
#                 'Authorization': f'Bearer {token}'
#             }
#         )
#
#         assert response.status_code == 200
#
#         login_user_request = LoginUserRequest(username=f"{user}", password="Pas!sw0rd")
#         response = requests.post(  # Логинимся как пользователь
#             url="http://localhost:4111/api/auth/token/login",
#             json=login_user_request.model_dump(),
#             headers={
#                 'Content-Type': 'application/json',
#                 'accept': f'application/json'
#             }
#         )
#
#         assert response.status_code == 200
#         token = response.json().get("token")
#
#         response = requests.post(  # Создаём счёт
#             url="http://localhost:4111/api/account/create",
#             headers={
#                 'accept': 'application/json',
#                 'Authorization': f'Bearer {token}'
#             }
#         )
#
#         assert response.status_code == 201
#         create_account_response = CreateAccountResponse(**response.json())
#         assert create_account_response.balance == 0
#         id = create_account_response.id
#
#
#         credit_request_request = CreditRequestRequest(accountId=id, amount=16000, termMonths=12)
#         credit_request_account = requests.post(
#             url="http://localhost:4111/api/credit/request",
#             json=credit_request_request.model_dump(),
#             headers = {
#                 'accept': 'application/json',
#                 'Authorization': f'Bearer {token}'
#             }
#         )
#         assert credit_request_account.status_code == 400
#         assert credit_request_account.json().get("error") == "Amount must be between 5000 and 15000"
