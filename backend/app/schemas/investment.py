from pydantic import BaseModel, Field


class InvestmentCreate(BaseModel):

    asset_name: str = Field(
        min_length=2,
        max_length=50
    )

    asset_type: str = Field(
        min_length=2,
        max_length=30
    )

    quantity: float = Field(
        gt=0,
        description="Units purchased"
    )

    buy_price: float = Field(
        gt=0,
        description="Purchase price per unit"
    )


class InvestmentUpdate(BaseModel):

    asset_name: str = Field(
        min_length=2,
        max_length=50
    )

    asset_type: str = Field(
        min_length=2,
        max_length=30
    )

    quantity: float = Field(
        gt=0
    )

    buy_price: float = Field(
        gt=0
    )