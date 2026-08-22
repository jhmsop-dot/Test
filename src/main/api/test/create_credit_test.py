import pytest
from sqlalchemy.exc import NoResultFound

from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.credit_crud import CreditCrudDb
from sqlalchemy.orm import Session
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_credit_request import CreateCreditRequest
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.create_user_request import CreateUserRequest


@pytest.mark.credit
class TestCreditRequest:
    def test_create_credit(
            self,
            api_manager: ApiManager,
            create_account_response: CreateAccountResponse,
            create_credit_request: CreateCreditRequest,
            create_user_credit_request: CreateUserCreditRequest,
            db_session: Session
    ):
        response = api_manager.user_steps.create_credit(create_user_credit_request, create_credit_request)
        assert response.balance == create_credit_request.amount

        credit_crud_db = CreditCrudDb.get_credit_by_id(db_session, response.credit_id)
        # assert credit_crud_db is not None
        assert credit_crud_db.id == response.credit_id, 'Кредит не создан'
        assert credit_crud_db.balance is not None, 'Поле баланса для созданного кредита отсутствует в бд'
        # assert credit_crud_db.credit_id == response.credit_id

    @pytest.mark.parametrize("amount", [0, 4999, 15001])
    def test_credit_invalid(self,
                            api_manager: ApiManager,
                            create_account_response: CreateAccountResponse,
                            create_credit_request: CreateCreditRequest,
                            create_user_credit_request: CreateUserCreditRequest,
                            db_session: Session,
                            amount: float):
        create_credit_request.amount = amount
        response = api_manager.user_steps.credit_invalid(create_user_credit_request, create_credit_request)

        try:
            CreditCrudDb.get_credit_by_id(db_session, response.credit_id)
        except AttributeError:
            ...
        else:
            raise ValueError
