from src.main.api.classes.api_manager import ApiManager
from src.main.api.fixtures.user_fixture import create_account_response
from src.main.api.models.create_account_response import CreateAccountResponse
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest
from sqlalchemy.orm import Session
from src.main.api.db.crud.credit_crud import CreditCrudDb
import pytest


class TestCreditRepay:
    def test_credit_repay(
            self, api_manager: ApiManager,
            create_user_credit_request: CreateUserCreditRequest,
            credit_repay_request: CreditRepayRequest,
            db_session: Session):
        response = api_manager.user_steps.credit_repay(create_user_credit_request, credit_repay_request)
        assert response.amount_deposited == credit_repay_request.amount
        credit_crud_db = CreditCrudDb.get_credit_by_id(db_session, response.credit_id)
        assert credit_crud_db.amount == response.amount_deposited
        assert credit_crud_db.balance == 0

    @pytest.mark.parametrize(
        "amount",
        [0]
    )
    def test_repay_invalid(self, api_manager: ApiManager,
                           create_user_credit_request: CreateUserCreditRequest,
                           credit_repay_request: CreditRepayRequest,
                           amount: float,
                           db_session: Session,
                           ):
        credit_repay_request.amount = amount
        api_manager.user_steps.repay_invalid(create_user_credit_request, credit_repay_request)

        credit_crud_db = CreditCrudDb.get_credit_by_id(db_session, credit_repay_request.credit_id)

        assert credit_crud_db.balance != 0
