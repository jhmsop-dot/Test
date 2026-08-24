from src.main.api.models.base_model import BaseModel
from pydantic import Field, ConfigDict


class AccountTransferResponse(BaseModel):
    model_config = ConfigDict(populate_by_name=True)
    from_id: int = Field(alias="fromAccountId")
    to_id: int = Field(alias="toAccountId")
    fromAccountIdBalance: float | int
