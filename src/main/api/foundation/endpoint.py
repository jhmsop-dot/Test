from src.main.api.models.account_deposit_request import AccountDepositRequest
from src.main.api.models.account_deposit_response import AccountDepositResponse
from src.main.api.models.base_model import BaseModel
from typing import Type, Optional
from dataclasses import dataclass
from src.main.api.models.credit_repay_request import CreditRepayRequest
from src.main.api.models.create_credit_request import CreateCreditRequest
from src.main.api.models.create_credit_response import CreateCreditResponse
from src.main.api.models.login_user_request import LoginUserRequest
from src.main.api.models.create_user_request import CreateUserRequest
from src.main.api.models.create_user_response import CreateUserResponse
from src.main.api.models.create_account_response import CreateAccountResponse
from enum import Enum
from src.main.api.models.account_transfer_request import AccountTransferRequest
from src.main.api.models.account_transfer_response import AccountTransferResponse
from src.main.api.models.login_user_response import LoginUserResponse
from src.main.api.models.credit_repay_response import CreditRepayResponse


@dataclass
class EndpointConfiguration:
    url: str
    request_model: Optional[Type[BaseModel]]
    response_model: Optional[Type[BaseModel]]


class Endpoint(Enum):
    ADMIN_CREATE_USER = EndpointConfiguration(
        request_model=CreateUserRequest,
        url="/admin/create",
        response_model=CreateUserResponse,
    )

    ADMIN_DELETE_USER = EndpointConfiguration(
        request_model=None,
        url="/admin/users",
        response_model=None
    )

    LOGIN_USER = EndpointConfiguration(
        request_model=LoginUserRequest,
        url="/auth/token/login",
        response_model=LoginUserResponse,
    )

    CREATE_ACCOUNT = EndpointConfiguration(
        request_model=None,
        url="/account/create",
        response_model=CreateAccountResponse,

    )

    DEPOSIT_ACCOUNT = EndpointConfiguration(
        request_model=AccountDepositRequest,
        url="/account/deposit",
        response_model=AccountDepositResponse,

    )

    TRANSFER_ACCOUNT = EndpointConfiguration(
        request_model=AccountTransferRequest,
        url="/account/transfer",
        response_model=AccountTransferResponse
    )

    CREATE_CREDIT = EndpointConfiguration(
        request_model=CreateCreditRequest,
        url="/credit/request",
        response_model=CreateCreditResponse
    )

    REPAY_CREDIT = EndpointConfiguration(
        request_model=CreditRepayRequest,
        url="/credit/repay",
        response_model=CreditRepayResponse,
    )
