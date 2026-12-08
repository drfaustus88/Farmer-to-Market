from sqlalchemy.orm import Session
from app.models.product import Product, ProductStatus
from app.models.user import User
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
