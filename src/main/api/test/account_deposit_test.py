import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.account_deposit_request import AccountDepositRequest


class TestAccountDeposit:
    def test_account_deposit(
            self,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            account_deposit_request: AccountDepositRequest
    ):
        response = api_manager.user_steps.deposit_account(create_user_request, account_deposit_request)
        assert response.balance == account_deposit_request.amount

    @pytest.mark.parametrize(
        "amount", [0, 9001]
    )
    def test_deposit_invalid(
            self,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            create_account_response: CreateAccountResponse,
            amount: float,
    ):
        api_manager.user_steps.deposit_invalid(
            create_user_request,
            AccountDepositRequest(accountId=create_account_response.id, amount=amount)
        )
