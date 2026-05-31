from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.security import hash_password, verify_password
from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate


def get(db: Session, user_id: int) -> User | None:
    return db.get(User, user_id)

def get_by_username(db: Session, username: str) -> User | None:
    return db.scalar(select(User).where(User.username == username))

def get_by_email(db: Session, email: str) -> User | None:
    return db.scalar(select(User).where(User.email == email))

def list_users(db: Session, skip: int = 0, limit: int = 20  ) -> list[User]:
    return list(db.scalars(select(User).offset(skip).limit(limit)))

def create(db: Session, data: UserCreate, *, is_superuser: bool = False) -> User:
    user = User(
        username=data.username,
        email=data.email,
        full_name=data.full_name,
        bio=data.bio,
        hashed_password=hash_password(data.password),
        is_superuser=is_superuser,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def update(db: Session, user: User, data: UserUpdate) -> User:
    field=data.model_dump(exclude_unset=True)
    password=field.pop("password", None)
    for key, value in field.items():
        setattr(user, key, value)
    if password:
        user.hashed_password=hash_password(password)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user

def delete(db: Session, user: User) -> None:
    db.delete(user)
    db.commit()
    
    
def authenticate(db: Session, username: str, password: str) -> User | None:
    user = get_by_username(db, username) or get_by_email(db, username)
    if user and verify_password(password, user.hashed_password):
        return user
    return None
