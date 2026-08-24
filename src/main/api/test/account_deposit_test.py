import pytest

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.account_deposit_request import AccountDepositRequest
from sqlalchemy.orm import Session


class TestAccountDeposit:
    def test_account_deposit(
            self,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            account_deposit_request: AccountDepositRequest,
            db_session: Session,
    ):
        response = api_manager.user_steps.deposit_account(create_user_request, account_deposit_request)
        assert response.balance == account_deposit_request.amount

        account_deposit_db = AccountCrudDb.get_account_by_id(db_session, response.id)
        assert account_deposit_db.id == response.id
        assert account_deposit_db.balance == account_deposit_request.amount

    @pytest.mark.parametrize(
        "amount", [0, 9001]
    )
    def test_deposit_invalid(
            self,
            api_manager: ApiManager,
            create_user_request: CreateUserRequest,
            create_account_response: CreateAccountResponse,
            amount: float,
            db_session: Session
    ):
        api_manager.user_steps.deposit_invalid(
            create_user_request,
            AccountDepositRequest(accountId=create_account_response.id, amount=amount)
        )

        account_deposit_db = AccountCrudDb.get_account_by_id(db_session, create_account_response.id)

        assert account_deposit_db.balance == 0
