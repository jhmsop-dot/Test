from src.main.api.foundation.requesters.validate_crud_requester import ValidateCrudRequester
from src.main.api.models.account_deposit_request import AccountDepositRequest
from src.main.api.foundation.requesters.crud_requester import CrudRequester
from src.main.api.models.account_transfer_request import AccountTransferRequest
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.specs.request_specs import RequestSpecs
from src.main.api.specs.responce_specs import ResponseSpecs
from src.main.api.steps.base_steps import BaseSteps
from src.main.api.foundation.endpoint import Endpoint
from src.main.api.models.create_credit_request import CreateCreditRequest


class UserSteps(BaseSteps):
    def create_account(self, create_user_request: CreateUserRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_created()
        ).post()
        return response

    def deposit_account(self, create_user_request: CreateUserRequest, account_deposit_request: AccountDepositRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(create_user_request.username, create_user_request.password),
            Endpoint.DEPOSIT_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(account_deposit_request)
        return response

    def deposit_invalid(self, create_user_request: CreateUserRequest, account_deposit_request: AccountDepositRequest):
        CrudRequester(
            RequestSpecs.auth_headers(create_user_request.username, create_user_request.password),
            Endpoint.DEPOSIT_ACCOUNT,
            ResponseSpecs.request_bad()
        ).post(account_deposit_request)

    def create_account_limit(self, create_user_request: CreateUserRequest):
        CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.CREATE_ACCOUNT,
            ResponseSpecs.request_conflict()
        ).post(create_user_request)

    def transfer_account(self, create_user_request: CreateUserRequest,
                         account_transfer_request: AccountTransferRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(create_user_request.username, create_user_request.password),
            Endpoint.TRANSFER_ACCOUNT,
            ResponseSpecs.request_ok()
        ).post(account_transfer_request)
        return response

    def transfer_invalid(self, create_user_request: CreateUserRequest,
                         account_transfer_request: AccountTransferRequest):
        CrudRequester(
            RequestSpecs.auth_headers(username=create_user_request.username, password=create_user_request.password),
            Endpoint.TRANSFER_ACCOUNT,
            ResponseSpecs.request_bad()
        ).post(account_transfer_request)

    def create_credit(self, create_user_credit_request: CreateUserCreditRequest, create_credit_request):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_credit_request.username,
                                      password=create_user_credit_request.password),
            Endpoint.CREATE_CREDIT,
            ResponseSpecs.request_created()
        ).post(create_credit_request)
        return response

    def credit_invalid(self, create_user_credit_request: CreateUserCreditRequest,
                       create_credit_request: CreateCreditRequest):
        CrudRequester(
            RequestSpecs.auth_headers(username=create_user_credit_request.username,
                                      password=create_user_credit_request.password),
            Endpoint.CREATE_CREDIT,
            ResponseSpecs.request_bad()
        ).post(create_credit_request)

    def credit_repay(self, create_user_credit_request: CreateUserCreditRequest,
                     credit_repay_request: CreditRepayRequest):
        response = ValidateCrudRequester(
            RequestSpecs.auth_headers(username=create_user_credit_request.username,
                                      password=create_user_credit_request.password),
            Endpoint.REPAY_CREDIT,
            ResponseSpecs.request_ok()
        ).post(credit_repay_request)
        return response

    def repay_invalid(self, create_user_credit_request: CreateUserCreditRequest,
                      credit_repay_request: CreditRepayRequest):
        CrudRequester(
            RequestSpecs.auth_headers(username=create_user_credit_request.username,
                                      password=create_user_credit_request.password),
            Endpoint.REPAY_CREDIT,
            ResponseSpecs.request_bad()
        ).post(credit_repay_request)
