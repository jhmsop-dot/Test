from src.main.api.classes.api_manager import ApiManager
from src.main.api.models.create_user_credit_request import CreateUserCreditRequest
from src.main.api.models.credit_repay_request import CreditRepayRequest


class TestCreditRepay:
    def test_credit_repay(
            self, api_manager: ApiManager,
            create_user_credit_request: CreateUserCreditRequest,
            credit_repay_request: CreditRepayRequest):
        response = api_manager.user_steps.credit_repay(create_user_credit_request, credit_repay_request)
        # assert response.amount_deposited == credit_repay_request.amount
