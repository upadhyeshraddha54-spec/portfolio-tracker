from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.investment import Investment
from app.schemas.investment import InvestmentCreate, InvestmentUpdate
from app.dependencies import get_current_user

router = APIRouter(
    prefix="/api/v1/investments",
    tags=["Investments"]
)


# ==========================
# CREATE INVESTMENT
# ==========================
@router.post("/")
def create_investment(
    data: InvestmentCreate,
    current_user=Depends(get_current_user)
):
    db: Session = SessionLocal()

    investment = Investment(
        asset_name=data.asset_name,
        asset_type=data.asset_type,
        quantity=data.quantity,
        buy_price=data.buy_price,
        owner_id=current_user["id"]
    )

    db.add(investment)
    db.commit()
    db.refresh(investment)

    return {
        "message": "Investment created successfully",
        "investment": investment
    }


# ==========================
# GET ALL INVESTMENTS
# ==========================
@router.get("/")
def get_investments(
    current_user=Depends(get_current_user)
):
    db: Session = SessionLocal()

    investments = (
        db.query(Investment)
        .filter(
            Investment.owner_id == current_user["id"]
        )
        .all()
    )

    return investments


# ==========================
# GET SINGLE INVESTMENT
# ==========================
@router.get("/{investment_id}")
def get_investment(
    investment_id: int,
    current_user=Depends(get_current_user)
):
    db: Session = SessionLocal()

    investment = (
        db.query(Investment)
        .filter(
            Investment.id == investment_id,
            Investment.owner_id == current_user["id"]
        )
        .first()
    )

    if not investment:
        raise HTTPException(
            status_code=404,
            detail="Investment not found"
        )

    return investment


# ==========================
# UPDATE INVESTMENT
# ==========================
@router.put("/{investment_id}")
def update_investment(
    investment_id: int,
    data: InvestmentUpdate,
    current_user=Depends(get_current_user)
):
    db: Session = SessionLocal()

    investment = (
        db.query(Investment)
        .filter(
            Investment.id == investment_id,
            Investment.owner_id == current_user["id"]
        )
        .first()
    )

    if not investment:
        raise HTTPException(
            status_code=404,
            detail="Investment not found"
        )

    investment.asset_name = data.asset_name
    investment.asset_type = data.asset_type
    investment.quantity = data.quantity
    investment.buy_price = data.buy_price

    db.commit()
    db.refresh(investment)

    return {
        "message": "Investment updated successfully",
        "investment": investment
    }


# ==========================
# DELETE INVESTMENT
# ==========================
@router.delete("/{investment_id}")
def delete_investment(
    investment_id: int,
    current_user=Depends(get_current_user)
):
    db: Session = SessionLocal()

    investment = (
        db.query(Investment)
        .filter(
            Investment.id == investment_id,
            Investment.owner_id == current_user["id"]
        )
        .first()
    )

    if not investment:
        raise HTTPException(
            status_code=404,
            detail="Investment not found"
        )

    db.delete(investment)
    db.commit()

    return {
        "message": "Investment deleted successfully"
    }