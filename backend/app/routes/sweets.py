from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from app import crud, schemas
from app.database import get_db
from app.auth import get_current_user, get_current_admin_user
from app.models import User

router = APIRouter()

@router.post("/", response_model=schemas.SweetResponse)
def create_sweet(
    sweet: schemas.SweetCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    return crud.create_sweet(db=db, sweet=sweet)

@router.get("/", response_model=List[schemas.SweetResponse])
def read_sweets(
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    sweets = crud.get_sweets(db, skip=skip, limit=limit)
    return sweets

@router.get("/search", response_model=List[schemas.SweetResponse])
def search_sweets(
    name: Optional[str] = Query(None),
    category: Optional[str] = Query(None),
    min_price: Optional[float] = Query(None),
    max_price: Optional[float] = Query(None),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    sweets = crud.search_sweets(
        db=db,
        name=name,
        category=category,
        min_price=min_price,
        max_price=max_price
    )
    return sweets

@router.get("/{sweet_id}", response_model=schemas.SweetResponse)
def read_sweet(
    sweet_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    sweet = crud.get_sweet_by_id(db, sweet_id=sweet_id)
    if sweet is None:
        raise HTTPException(status_code=404, detail="Sweet not found")
    return sweet

@router.put("/{sweet_id}", response_model=schemas.SweetResponse)
def update_sweet(
    sweet_id: int,
    sweet_update: schemas.SweetUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    sweet = crud.update_sweet(db, sweet_id=sweet_id, sweet_update=sweet_update)
    if sweet is None:
        raise HTTPException(status_code=404, detail="Sweet not found")
    return sweet

@router.delete("/{sweet_id}")
def delete_sweet(
    sweet_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_admin_user)
):
    success = crud.delete_sweet(db, sweet_id=sweet_id)
    if not success:
        raise HTTPException(status_code=404, detail="Sweet not found")
    return {"message": "Sweet deleted successfully"}