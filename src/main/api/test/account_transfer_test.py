import pytest
from sqlalchemy.orm import Session
from src.main.api.db.crud.account_crud import AccountCrudDb
from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.account_transfer_request import AccountTransferRequest


@pytest.mark.transfer
class TestAccountTransfer:
    def test_account_transfer(
            self,
            api_manager: ApiManager,
            create_account_response: CreateAccountResponse,
            create_user_request: CreateUserRequest,
            account_transfer_request: AccountTransferRequest,
            db_session: Session
    ):
        response = api_manager.user_steps.transfer_account(create_user_request, account_transfer_request)
        assert response.fromAccountIdBalance == 0
        account_from_db = AccountCrudDb.get_account_by_id(db_session, response.fromAccountId)
        account_to_db = AccountCrudDb.get_account_by_id(db_session, response.toAccountId)
        assert account_from_db.balance is not None, 'Поле баланса для созданного аккаунта отсутствует в бд'
        assert account_to_db.balance is not None

    @pytest.mark.parametrize(
        'amount',
        [499, 100])
    def test_transfer_invalid(
            self,
            api_manager: ApiManager,
            create_account_response: CreateAccountResponse,
            create_user_request: CreateUserRequest,
            amount: float,
    ):
        transfer_request = AccountTransferRequest(fromAccountId=create_account_response.id,
                                                  toAccountId=create_account_response.id,
                                                  amount=amount)
        api_manager.user_steps.transfer_invalid(create_user_request, transfer_request)
