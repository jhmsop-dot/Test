from src.main.api.models.base_model import BaseModel
from pydantic import Field, ConfigDict
from typing import Annotated
from src.main.api.generators.creation_rule import CreationRule


class CreateCreditRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    account_id: int = Field(alias='accountId')
    amount: Annotated[float, CreationRule(min_value=5000, max_value=15000.0)]
    term_months: Annotated[int, CreationRule(min_value=1, max_value=60)] = Field(alias='termMonths')
