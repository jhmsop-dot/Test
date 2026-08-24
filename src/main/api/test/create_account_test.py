import pytest
from sqlalchemy.orm import Session
from src.main.api.classes.api_manager import ApiManager
from src.main.api.db.crud.account_crud import AccountCrudDb
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.db.models.account_table import Account


@pytest.mark.api
class TestCreateAccount:
    def test_create_account(self, db_session: Session, api_manager: ApiManager, create_user_request: CreateUserRequest):
        response = api_manager.user_steps.create_account(create_user_request)

        assert response.balance == 0

        account_from_db = AccountCrudDb.get_account_by_id(db_session, response.id)

        assert account_from_db.id == response.id, 'Аккаунт не создан'
        assert account_from_db.balance is not None, 'Поле баланса для созданного аккаунта отсутствует в бд'

    def test_account_max(self, db_session: Session,
                         api_manager: ApiManager,
                         create_user_request: CreateUserRequest,
                         account_max_request: CreateUserRequest):
        response = api_manager.user_steps.create_account(account_max_request)
        assert response.balance == 0

        account_from_db = AccountCrudDb.get_account_by_id(db_session, response.id)
        assert account_from_db.id == response.id, 'Аккаунт не создан'
        assert account_from_db.balance == 0, 'Поле баланса для созданного аккаунта отсутствует в бд'

    def test_account_admin(self, db_session: Session, api_manager: ApiManager):
        before_account = db_session.query(Account).count()
        api_manager.admin_steps.create_account_admin()
        after_count = db_session.query(Account).count()
        assert after_count == before_account
