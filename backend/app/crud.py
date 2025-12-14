from sqlalchemy.orm import Session
from passlib.context import CryptContext
from app import models, schemas

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def get_user_by_username(db: Session, username: str):
    return db.query(models.User).filter(models.User.username == username).first()


def get_user_by_email(db: Session, email: str):
    return db.query(models.User).filter(models.User.email == email).first()


def create_user(db: Session, user: schemas.UserCreate):
    hashed_password = pwd_context.hash(user.password)
    db_user = models.User(
        email=user.email,
        username=user.username,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user


def authenticate_user(db: Session, username: str, password: str):
    user = get_user_by_username(db, username)
    if not user:
        return False
    if not pwd_context.verify(password, user.hashed_password):
        return False
    return user


def create_sweet(db: Session, sweet: schemas.SweetCreate):
    db_sweet = models.Sweet(**sweet.dict())
    db.add(db_sweet)
    db.commit()
    db.refresh(db_sweet)
    return db_sweet


def get_sweets(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.Sweet).offset(skip).limit(limit).all()


def get_sweet_by_id(db: Session, sweet_id: int):
    return db.query(models.Sweet).filter(models.Sweet.id == sweet_id).first()


def update_sweet(db: Session, sweet_id: int, sweet_update: schemas.SweetUpdate):
    db_sweet = get_sweet_by_id(db, sweet_id)
    if not db_sweet:
        return None

    update_data = sweet_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_sweet, field, value)

    db.commit()
    db.refresh(db_sweet)
    return db_sweet


def delete_sweet(db: Session, sweet_id: int):
    db_sweet = get_sweet_by_id(db, sweet_id)
    if not db_sweet:
        return False

    db.delete(db_sweet)
    db.commit()
    return True


def search_sweets(db: Session, name: str = None, category: str = None,
                  min_price: float = None, max_price: float = None):
    query = db.query(models.Sweet)

    if name:
        query = query.filter(models.Sweet.name.ilike(f"%{name}%"))
    if category:
        query = query.filter(models.Sweet.category == category)
    if min_price is not None:
        query = query.filter(models.Sweet.price >= min_price)
    if max_price is not None:
        query = query.filter(models.Sweet.price <= max_price)

    return query.all()


def purchase_sweet(db: Session, sweet_id: int, quantity: int = 1):
    db_sweet = get_sweet_by_id(db, sweet_id)
    if not db_sweet or db_sweet.quantity < quantity:
        return None

    db_sweet.quantity -= quantity
    db.commit()
    db.refresh(db_sweet)
    return db_sweet


def restock_sweet(db: Session, sweet_id: int, quantity: int):
    db_sweet = get_sweet_by_id(db, sweet_id)
    if not db_sweet:
        return None

    db_sweet.quantity += quantity
    db.commit()
    db.refresh(db_sweet)
    return db_sweet