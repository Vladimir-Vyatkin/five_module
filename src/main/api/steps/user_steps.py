from http.client import responses

from src.main.api.fixtures.deposit_fixture import deposit_request
from src.main.api.fixtures.user_fixture import create_user_request
from src.main.api.foundation.endpoint import Endpoint
from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_request_request import CreditRequestRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.deposit_account_request import DepositAccountRequest
from src.main.api.models.transfer_account_request import TransferAccountRequest
from src.main.api.specs.response_specs import ResponseSpecs
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.steps.base_steps import BaseSteps
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.generators.random_generator import random_credit_amount
from src.main.api.generators.random_generator import random_deposit_amount

class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()

        return response



    def deposit_to_account(self, create_user_request: CreateUserRequest, deposit_request: DepositAccountRequest = None,
                           expect_success: bool = True):
        if deposit_request is None:
            # Старое поведение — создаём аккаунт сами и депозитим без указания суммы
            create_account_response = self.create_account(create_user_request)
            deposit_request = DepositAccountRequest(
                accountId=create_account_response.id
            )

        request_spec = RequestSpecs.auth_headers(
            username=create_user_request.username,
            password=create_user_request.password
        )

        if expect_success:
            response = ValidateCrudRequester(
                request_spec,
                Endpoint.DEPOSIT_ACCOUNT,
                ResponseSpecs.request_ok()
            ).post(deposit_request)
        else:
            response = CrudRequester(
                request_spec,
                Endpoint.DEPOSIT_ACCOUNT,
                ResponseSpecs.request_bad()
            ).post(deposit_request)

        return response

    def deposit_to_account_invalid(self, create_user_request: CreateUserRequest):
        create_account_response = self.create_account(create_user_request)
        deposit_request = DepositAccountRequest(
            accountId=create_account_response.id,
            amount=random_deposit_amount(0, 999) or random_deposit_amount(9001, 100000)
        )

        return self.deposit_to_account(create_user_request, deposit_request, expect_success=False)



    def transfer_account(self, sender_account: dict, receiver_account: dict, amount: float,
                         expect_success: bool = True):
        transfer_request = TransferAccountRequest(
            fromAccountId=sender_account["account_id"],
            toAccountId=receiver_account["account_id"],
            amount=amount
        )

        request_spec = RequestSpecs.auth_headers(
            username=sender_account["user"].username,
            password=sender_account["user"].password
        )

        if expect_success:
            # Позитивный сценарий — ждём 200 и модель ответа
            response = ValidateCrudRequester(
                request_spec,
                Endpoint.TRANSFER_ACCOUNT,
                ResponseSpecs.request_ok()
            ).post(transfer_request)
        else:
            # Негативный сценарий — ждём 422, сырой ответ без парсинга в модель
            response = CrudRequester(
                request_spec,
                Endpoint.TRANSFER_ACCOUNT,
                ResponseSpecs.request_unprocessable_entity()
            ).post(transfer_request)

        return response



    def credit_request(self, create_user_request: CreateUserRequest, amount: float = None,
                       expect_success: bool = True):
        create_account_response = self.create_account(create_user_request)
        credit_request = CreditRequestRequest(
            accountId=create_account_response.id,
            amount=amount if amount is not None else random_credit_amount(5000, 15000),
            termMonths=12
        )

        request_spec = RequestSpecs.auth_headers(
            username=create_user_request.username,
            password=create_user_request.password
        )

        if expect_success:
            response = ValidateCrudRequester(
                request_spec,
                Endpoint.CREDIT_REQUEST,
                ResponseSpecs.request_created()
            ).post(credit_request)
        else:
            response = CrudRequester(
                request_spec, Endpoint.CREDIT_REQUEST, ResponseSpecs.request_bad()
            ).post(credit_request)

        return response


    def credit_request_invalid_amount(self, create_user_request: CreateUserRequest):
        return self.credit_request(
            create_user_request,
            amount=random_credit_amount(15001, 100000),
            expect_success=False
        )


    def credit_repay(self, create_user_request: CreateUserRequest, credit_id: int = None, account_id: int = None, amount: float = None):
        if credit_id is None or account_id is None:
            create_account_response = self.create_account(create_user_request)

            request_spec = RequestSpecs.auth_headers(
                username=create_user_request.username,
                password=create_user_request.password
            )

            credit_amount = random_deposit_amount(5000, 15000)
            credit_req = CreditRequestRequest(
                accountId=create_account_response.id,
                amount=credit_amount,
                termMonths=12
            )
            credit_response = ValidateCrudRequester(
                request_spec,
                Endpoint.CREDIT_REQUEST,
                ResponseSpecs.request_created()
            ).post(credit_req)

            credit_id = credit_response.creditId
            account_id = create_account_response.id
            amount = amount if amount is not None else credit_amount


        credit_repay_request = CreditRepayRequest(
            creditId=credit_id,
            accountId=account_id,
            amount=amount
        )

        request_spec = RequestSpecs.auth_headers(
            username=create_user_request.username,
            password=create_user_request.password
        )

        response = ValidateCrudRequester(
            request_spec,
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_ok()
        ).post(credit_repay_request)

        return response


    def credit_repay_invalid_amount(self, create_user_request: CreateUserRequest):
        create_account_response = self.create_account(create_user_request)

        request_spec = RequestSpecs.auth_headers(
            username=create_user_request.username,
            password=create_user_request.password
        )

        credit_amount = random_deposit_amount(5000, 15000)
        credit_req = CreditRequestRequest(
            accountId=create_account_response.id,
            amount=credit_amount,
            termMonths=12
        )
        credit_response = ValidateCrudRequester(
            request_spec,
            Endpoint.CREDIT_REQUEST,
            ResponseSpecs.request_created()
        ).post(credit_req)

        credit_id = credit_response.creditId
        account_id = create_account_response.id

        # Счёт не пополняется - на нём 0, поэтому погашение должно проваливаться
        credit_repay_request = CreditRepayRequest(
            creditId=credit_id,
            accountId=account_id,
            amount=credit_amount / 2
        )

        response = CrudRequester(
            request_spec,
            Endpoint.CREDIT_REPAY,
            ResponseSpecs.request_unprocessable_entity()
        ).post(credit_repay_request)

        return response


