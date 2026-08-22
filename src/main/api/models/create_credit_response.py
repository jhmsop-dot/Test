from src.main.api.models.base_model import BaseModel
from pydantic import Field, ConfigDict


class CreateCreditResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    account_id: int = Field(alias='id')  # запрос возращает id, а не account_id
    amount: float
    term_months: int = Field(alias='termMonths')
    balance: float
    credit_id: int = Field(alias='creditId')
