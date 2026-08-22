from sqlalchemy.orm import Session
from src.main.api.db.models.credit_table import Credit


class CreditCrudDb:

    def get_credit_by_id(db, credit_id: int):
        return db.query(Credit).filter_by(id=credit_id).first()

    @staticmethod
    def delete_credit(db: Session, credit_id: int) -> None:
        credit = db.query(Credit).filter_by(id=credit_id).first()
        if credit:
            db.delete(credit)
            db.commit()
