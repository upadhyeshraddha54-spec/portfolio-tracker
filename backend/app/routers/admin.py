from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.schemas.user import UserCreate
from app.auth import hash_password
from sqlalchemy import func

from app.database import SessionLocal
from app.models.user import User
from app.models.investment import Investment
from app.dependencies import get_current_user

router = APIRouter(
    prefix="/api/v1/admin",
    tags=["Admin"]
)


# -----------------------------
# Check Admin Access
# -----------------------------
def admin_required(current_user):

    if current_user.get("role") != "admin":

        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )

    return current_user


# -----------------------------
# Get All Users
# -----------------------------
@router.get("/users")
def get_all_users(
    current_user=Depends(get_current_user)
):

    admin_required(current_user)

    db: Session = SessionLocal()

    users = db.query(User).all()

    return users


# -----------------------------
# Get All Investments
# -----------------------------
@router.get("/investments")
def get_all_investments(
    current_user=Depends(get_current_user)
):

    admin_required(current_user)

    db: Session = SessionLocal()

    investments = db.query(
        Investment
    ).all()

    return investments


# -----------------------------
# Delete Any Investment
# -----------------------------
@router.delete(
    "/investments/{investment_id}"
)
def delete_any_investment(
    investment_id: int,
    current_user=Depends(get_current_user)
):

    admin_required(current_user)

    db: Session = SessionLocal()

    investment = db.query(
        Investment
    ).filter(
        Investment.id == investment_id
    ).first()

    if not investment:

        raise HTTPException(
            status_code=404,
            detail="Investment not found"
        )

    db.delete(investment)
    db.commit()

    return {
        "message":
        "Investment deleted by admin"
    }
@router.post("/users")
def create_user(
    user: UserCreate,
    current_user=Depends(get_current_user)
):
    if current_user["role"] != "admin":
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )

    db = SessionLocal()

    existing = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    new_user = User(
        name=user.name,
        email=user.email,
        hashed_password=hash_password(user.password),
        role=user.role
    )

    db.add(new_user)
    db.commit()

    return {
        "message": "User created by admin"
    }
@router.get("/stats")
def get_stats(
    current_user=Depends(get_current_user)
):

    admin_required(current_user)

    db = SessionLocal()

    total_accounts = db.query(User).count()

    total_users = db.query(User).filter(
        User.role == "user"
    ).count()

    total_admins = db.query(User).filter(
        User.role == "admin"
    ).count()

    total_investments = db.query(
        Investment
    ).count()

    return {
        "total_accounts": total_accounts,
        "total_users": total_users,
        "total_admins": total_admins,
        "total_investments": total_investments
    }
@router.get("/recent-users")
def get_recent_users(
    current_user=Depends(get_current_user)
):

    admin_required(current_user)

    db: Session = SessionLocal()

    users = db.query(User)\
        .order_by(User.id.desc())\
        .limit(5)\
        .all()

    return users
