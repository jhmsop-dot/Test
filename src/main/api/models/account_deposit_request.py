from typing import Annotated
from pydantic import Field, ConfigDict
from src.main.api.generators.creation_rule import CreationRule
from src.main.api.models.base_model import BaseModel


class AccountDepositRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    account_id: int = Field(alias="accountId")
    amount: Annotated[float, CreationRule(min_value=1000.0, max_value=9000.0)]
