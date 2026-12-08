from fastapi import APIRouter, Request, Depends, Form, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from datetime import datetime

from app.database import get_db
from app.models.user import UserRole
from app.models.product import ProductCategory
from app.services.auth import get_user_by_id
from app.services.product import (
    get_products_by_farmer,
    create_product,
    get_product_by_id,
    delete_product,
    count_farmer_products,
)
from app.schemas.product import ProductCreate

router = APIRouter(prefix="/farmer", tags=["Farmer"])
templates = Jinja2Templates(directory="app/templates")


def require_farmer(request: Request, db: Session):
    """Check if user is logged in and is a farmer. Returns user or None."""
    user_id = request.session.get("user_id")
    if not user_id:
        return None
    user = get_user_by_id(db, user_id)
    if not user or user.role != UserRole.FARMER:
        return None
    return user


@router.get("/dashboard", response_class=HTMLResponse)
async def farmer_dashboard(request: Request, db: Session = Depends(get_db)):
    user = require_farmer(request, db)
    if not user:
        return RedirectResponse(url="/login", status_code=status.HTTP_302_FOUND)

    products = get_products_by_farmer(db, user.id)
    product_count = len(products)

    return templates.TemplateResponse(
        "farmer/dashboard.html",
        {
            "request": request,
            "title": "Farmer Dashboard | Farmer-to-Market",
            "page": "dashboard",
            "user": {
                "id": user.id,
                "name": user.full_name,
                "role": user.role.value,
                "email": user.email,
            },
            "products": products,
            "product_count": product_count,
            "farm_name": user.farmer_profile.farm_name if user.farmer_profile else None,
            "province": user.farmer_profile.province if user.farmer_profile else None,
        },
    )


@router.get("/products/new", response_class=HTMLResponse)
async def new_product_page(request: Request, db: Session = Depends(get_db)):
    user = require_farmer(request, db)
    if not user:
        return RedirectResponse(url="/login", status_code=status.HTTP_302_FOUND)

    return templates.TemplateResponse(
        "farmer/product_form.html",
        {
            "request": request,
            "title": "Add Product | Farmer-to-Market",
            "page": "dashboard",
            "user": {
                "id": user.id,
                "name": user.full_name,
                "role": user.role.value,
            },
            "error": None,
            "form_data": {},
            "categories": [c.value for c in ProductCategory],
            "is_edit": False,
        },
    )


@router.post("/products/new", response_class=HTMLResponse)
async def create_product_submit(
    request: Request,
    name: str = Form(...),
    category: str = Form(...),
    unit: str = Form(...),
    price_per_unit: float = Form(...),
    quantity_available: float = Form(...),
    variety: str = Form(""),
    description: str = Form(""),
    harvest_date: str = Form(""),
    is_organic: str = Form("off"),
    db: Session = Depends(get_db),
):
    user = require_farmer(request, db)
    if not user:
        return RedirectResponse(url="/login", status_code=status.HTTP_302_FOUND)

    form_data = {
        "name": name,
        "category": category,
        "unit": unit,
        "price_per_unit": price_per_unit,
        "quantity_available": quantity_available,
        "variety": variety,
        "description": description,
        "harvest_date": harvest_date,
        "is_organic": is_organic == "on",
    }

    errors = []

    if price_per_unit <= 0:
        errors.append("Price must be greater than zero.")
    if quantity_available < 0:
        errors.append("Quantity cannot be negative.")

    try:
        cat = ProductCategory(category)
    except ValueError:
        errors.append("Invalid category selected.")
        cat = None

    parsed_date = None
    if harvest_date:
        try:
            parsed_date = datetime.strptime(harvest_date, "%Y-%m-%d").date()
        except ValueError:
            errors.append("Invalid harvest date format.")

    if errors:
        return templates.TemplateResponse(
            "farmer/product_form.html",
            {
                "request": request,
                "title": "Add Product | Farmer-to-Market",
                "page": "dashboard",
                "user": {"id": user.id, "name": user.full_name, "role": user.role.value},
                "error": " ".join(errors),
                "form_data": form_data,
                "categories": [c.value for c in ProductCategory],
                "is_edit": False,
            },
            status_code=status.HTTP_400_BAD_REQUEST,
        )

    product_data = ProductCreate(
        name=name,
        category=cat,
        variety=variety or None,
        description=description or None,
        unit=unit,
        price_per_unit=price_per_unit,
        quantity_available=quantity_available,
        harvest_date=parsed_date,
        is_organic=is_organic == "on",
    )

    create_product(db, user.id, product_data)

    return RedirectResponse(
        url="/farmer/dashboard", status_code=status.HTTP_302_FOUND
    )


@router.post("/products/{product_id}/delete")
async def delete_product_route(
    product_id: int,
    request: Request,
    db: Session = Depends(get_db),
):
    user = require_farmer(request, db)
    if not user:
        return RedirectResponse(url="/login", status_code=status.HTTP_302_FOUND)

    product = get_product_by_id(db, product_id)
    if not product or product.farmer_id != user.id:
        return RedirectResponse(url="/farmer/dashboard", status_code=status.HTTP_302_FOUND)

    delete_product(db, product)
    return RedirectResponse(url="/farmer/dashboard", status_code=status.HTTP_302_FOUND)
