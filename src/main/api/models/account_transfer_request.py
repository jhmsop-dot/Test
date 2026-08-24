from src.main.api.models.base_model import BaseModel
from src.main.api.generators.creation_rule import CreationRule
from typing import Annotated
from pydantic import Field, ConfigDict


class AccountTransferRequest(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    from_account_id: int = Field(alias="fromAccountId")
    to_account_id: int = Field(alias="toAccountId")
    amount: Annotated[float, CreationRule(min_value=1000.0, max_value=9000.0)]
