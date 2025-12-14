from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app import crud, schemas
from app.database import get_db
from app.auth import get_current_user, get_current_admin_user
from app.models import User

router = APIRouter()

@router.post("/sweets/{sweet_id}/purchase", response_model=schemas.SweetResponse)
def purchase_sweet(
    sweet_id: int,
    quantity: int = 1,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    sweet = crud.purchase_sweet(db, sweet_id=sweet_id, quantity=quantity)
    if sweet is None:
        raise HTTPException(
            status_code=400,
            detail="Not enough stock or sweet not found"
        )
    return sweet

@router.post("/sweets/{sweet_id}/restock", response_model=schemas.SweetResponse)
def restock_sweet(
    sweet_id: int,
    quantity: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    sweet = crud.restock_sweet(db, sweet_id=sweet_id, quantity=quantity)
    if sweet is None:
        raise HTTPException(status_code=404, detail="Sweet not found")
    return sweet