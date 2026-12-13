from pydantic import Field
from src.main.api.models.base_model import BaseModel
from src.main.api.generators.random_generator import random_deposit_amount

class DepositAccountRequest(BaseModel):
    accountId: int
    # amount: float = Field(default_factory=lambda: random.uniform(1000, 9000))
    amount: float = Field(default_factory=random_deposit_amount)