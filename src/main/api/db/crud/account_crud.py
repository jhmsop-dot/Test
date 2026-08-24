from sqlalchemy.orm import Session
from src.main.api.db.models.account_table import Account
from sqlalchemy import exists, select


class AccountCrudDb:
    @staticmethod
    def get_account_by_id(db: Session, account_id: int) -> Account | None:
        return db.query(Account).filter_by(id=account_id).first()

    @staticmethod
    def account_exists(db: Session) -> bool:
        return db.scalar(select(exists().where(Account.id.isnot(None))))

    @staticmethod
    def delete_account(db: Session, account_id: int) -> None:
        account = db.query(Account).filter_by(id=account_id).first()
        if account:
            db.delete(account)
            db.commit()
