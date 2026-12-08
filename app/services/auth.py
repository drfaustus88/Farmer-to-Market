from passlib.context import CryptContext
from sqlalchemy.orm import Session
from app.models.user import User, UserRole, FarmerProfile, BuyerProfile
from app.schemas.user import UserCreate

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)


def get_user_by_email(db: Session, email: str) -> User | None:
    return db.query(User).filter(User.email == email.lower()).first()


def get_user_by_phone(db: Session, phone: str) -> User | None:
    return db.query(User).filter(User.phone == phone).first()


def get_user_by_id(db: Session, user_id: int) -> User | None:
    return db.query(User).filter(User.id == user_id).first()


def create_user(db: Session, user_data: UserCreate) -> User:
    """Create a new user and the appropriate profile"""
    hashed = hash_password(user_data.password)

    user = User(
        email=user_data.email.lower(),
        phone=user_data.phone,
        hashed_password=hashed,
        full_name=user_data.full_name.strip(),
        role=user_data.role,
    )
    db.add(user)
    db.flush()  # Get the user.id before committing

    # Create role-specific profile
    if user_data.role == UserRole.FARMER:
        profile = FarmerProfile(
            user_id=user.id,
            farm_name=f"{user_data.full_name}'s Farm",
            province="Gauteng",  # Default – user can update later
        )
        db.add(profile)
    elif user_data.role == UserRole.BUYER:
        profile = BuyerProfile(
            user_id=user.id,
            business_type="consumer",
        )
        db.add(profile)

    db.commit()
    db.refresh(user)
    return user


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    user = get_user_by_email(db, email)
    if not user:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    if not user.is_active:
        return None
    return user
