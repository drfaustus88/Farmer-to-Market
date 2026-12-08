from sqlalchemy.orm import Session, joinedload
from sqlalchemy import or_
from app.models.product import Product, ProductStatus, ProductCategory
from app.models.user import User, FarmerProfile
from app.schemas.product import ProductCreate, ProductUpdate


def get_products_by_farmer(db: Session, farmer_id: int) -> list[Product]:
    return (
        db.query(Product)
        .filter(Product.farmer_id == farmer_id)
        .order_by(Product.created_at.desc())
        .all()
    )


def get_product_by_id(db: Session, product_id: int) -> Product | None:
    return db.query(Product).filter(Product.id == product_id).first()


def get_public_products(
    db: Session,
    province: str | None = None,
    category: str | None = None,
    search: str | None = None,
) -> list[Product]:
    """Return available products for the public Find Produce page."""
    query = (
        db.query(Product)
        .join(User, Product.farmer_id == User.id)
        .outerjoin(FarmerProfile, FarmerProfile.user_id == User.id)
        .options(joinedload(Product.farmer).joinedload(User.farmer_profile))
        .filter(Product.status == ProductStatus.AVAILABLE)
        .filter(Product.quantity_available > 0)
    )

    if province:
        # Match against farmer profile province (case-insensitive)
        query = query.filter(FarmerProfile.province.ilike(f"%{province}%"))

    if category:
        try:
            cat_enum = ProductCategory(category.lower())
            query = query.filter(Product.category == cat_enum)
        except ValueError:
            pass

    if search:
        term = f"%{search.strip()}%"
        query = query.filter(
            or_(
                Product.name.ilike(term),
                Product.variety.ilike(term),
                Product.description.ilike(term),
            )
        )

    return query.order_by(Product.created_at.desc()).all()


def create_product(db: Session, farmer_id: int, data: ProductCreate) -> Product:
    product = Product(
        farmer_id=farmer_id,
        name=data.name.strip(),
        category=data.category,
        variety=data.variety.strip() if data.variety else None,
        description=data.description.strip() if data.description else None,
        unit=data.unit.strip(),
        price_per_unit=data.price_per_unit,
        quantity_available=data.quantity_available,
        harvest_date=data.harvest_date,
        is_organic=data.is_organic,
        status=ProductStatus.AVAILABLE,
    )
    db.add(product)
    db.commit()
    db.refresh(product)
    return product


def update_product(db: Session, product: Product, data: ProductUpdate) -> Product:
    update_data = data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(product, field, value)
    db.commit()
    db.refresh(product)
    return product


def delete_product(db: Session, product: Product) -> None:
    db.delete(product)
    db.commit()


def count_farmer_products(db: Session, farmer_id: int) -> int:
    return db.query(Product).filter(Product.farmer_id == farmer_id).count()
