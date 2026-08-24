import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.account_deposit_request import AccountDepositRequest
from src.main.api.models.account_transfer_request import AccountTransferRequest
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_credit_request import CreateCreditRequest
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.generators.model_generator import RandomModelGenerator
from src.main.api.models.credit_repay_request import CreditRepayRequest


@pytest.fixture
def create_user_request(api_manager: ApiManager):
    user_request = RandomModelGenerator.generate(CreateUserRequest)
    api_manager.admin_steps.create_user(user_request)
    return user_request


@pytest.fixture
def create_account_response(api_manager: ApiManager, create_user_request: CreateUserRequest):
    response = api_manager.user_steps.create_account(create_user_request)
    return response


@pytest.fixture
def account_deposit_request(
        api_manager: ApiManager,
        create_account_response: CreateAccountResponse,
        create_user_request: CreateUserRequest,
):
    deposit_request = RandomModelGenerator.generate(AccountDepositRequest)
    deposit_request.account_id = create_account_response.id
    return deposit_request


@pytest.fixture
def account_transfer_request(
        api_manager: ApiManager,
        create_account_response: CreateAccountResponse,
        create_user_request: CreateUserRequest,
        account_deposit_request: AccountDepositRequest
):
    deposit_request = api_manager.user_steps.deposit_account(create_user_request, account_deposit_request)
    response = AccountTransferRequest(
        fromAccountId=deposit_request.id,
        toAccountId=api_manager.user_steps.create_account(create_user_request).id,
        amount=deposit_request.balance)

    return response


@pytest.fixture
def insufficient_transfer_request(
        api_manager: ApiManager,
        create_account_response: CreateAccountResponse,
        create_user_request: CreateUserRequest,
        account_deposit_request: AccountDepositRequest
):
    deposit_request = AccountTransferRequest(
        fromAccountId=account_deposit_request.account_id,
        toAccountId=api_manager.user_steps.create_account(create_user_request).id,
        amount=account_deposit_request.amount,
    )

    return deposit_request


@pytest.fixture
def create_user_credit_request(api_manager: ApiManager, create_user_request: CreateUserCreditRequest):
    user_request = RandomModelGenerator.generate(CreateUserCreditRequest)
    api_manager.admin_steps.create_user_credit(user_request)
    return user_request


@pytest.fixture
def create_credit_request(
        api_manager: ApiManager,
        create_user_credit_request: CreateUserCreditRequest,
        create_account_response: CreateAccountResponse,
):
    credit_request = RandomModelGenerator.generate(CreateCreditRequest)
    credit_request.account_id = api_manager.user_steps.create_account(create_user_credit_request).id
    return credit_request


@pytest.fixture
def credit_repay_request(
        api_manager: ApiManager,
        create_credit_request: CreateCreditRequest,
        create_user_credit_request: CreateUserCreditRequest,
):
    credit_request = api_manager.user_steps.create_credit(create_user_credit_request, create_credit_request)
    response = CreditRepayRequest(creditId=credit_request.credit_id, accountId=credit_request.account_id,
                                  amount=create_credit_request.amount)
    return response


@pytest.fixture
def account_max_request(
        api_manager: ApiManager,
        create_user_request: CreateUserRequest, ):
    api_manager.user_steps.create_account(create_user_request)

    return create_user_request


@pytest.fixture
def account_limit_request(
        api_manager: ApiManager,
        account_max_request: CreateUserRequest
):
    api_manager.user_steps.create_account(account_max_request)
    api_manager.user_steps.create_account(account_max_request)
    return account_max_request
