from fastapi import APIRouter, Request, Depends, Form, status
from fastapi.responses import HTMLResponse, RedirectResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.user import UserRole
from app.services.auth import (
    create_user,
    authenticate_user,
    get_user_by_email,
    get_user_by_phone,
)
from app.schemas.user import UserCreate

router = APIRouter(tags=["Authentication"])
templates = Jinja2Templates(directory="app/templates")


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    # If already logged in, redirect to home
    if request.session.get("user_id"):
        return RedirectResponse(url="/", status_code=status.HTTP_302_FOUND)

    return templates.TemplateResponse(
        "login.html",
        {
            "request": request,
            "title": "Login | Farmer-to-Market",
            "page": "login",
            "error": None,
        },
    )


@router.post("/login", response_class=HTMLResponse)
async def login_submit(
    request: Request,
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db),
):
    user = authenticate_user(db, email, password)

    if not user:
        return templates.TemplateResponse(
            "login.html",
            {
                "request": request,
                "title": "Login | Farmer-to-Market",
                "page": "login",
                "error": "Invalid email or password. Please try again.",
                "email": email,
            },
            status_code=status.HTTP_401_UNAUTHORIZED,
        )

    # Store user info in session
    request.session["user_id"] = user.id
    request.session["user_name"] = user.full_name
    request.session["user_role"] = user.role.value
    request.session["user_email"] = user.email

    return RedirectResponse(url="/", status_code=status.HTTP_302_FOUND)


@router.get("/register", response_class=HTMLResponse)
async def register_page(request: Request):
    if request.session.get("user_id"):
        return RedirectResponse(url="/", status_code=status.HTTP_302_FOUND)

    return templates.TemplateResponse(
        "register.html",
        {
            "request": request,
            "title": "Register | Farmer-to-Market",
            "page": "register",
            "error": None,
            "form_data": {},
        },
    )


@router.post("/register", response_class=HTMLResponse)
async def register_submit(
    request: Request,
    full_name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(...),
    role: str = Form(...),
    password: str = Form(...),
    password_confirm: str = Form(...),
    db: Session = Depends(get_db),
):
    form_data = {
        "full_name": full_name,
        "email": email,
        "phone": phone,
        "role": role,
    }

    # Basic validation
    errors = []

    if password != password_confirm:
        errors.append("Passwords do not match.")

    if len(password) < 8:
        errors.append("Password must be at least 8 characters long.")

    if role not in ["farmer", "buyer"]:
        errors.append("Please select a valid role.")

    # Check if email already exists
    if get_user_by_email(db, email):
        errors.append("An account with this email already exists.")

    # Check if phone already exists
    cleaned_phone = phone.replace(" ", "").replace("-", "")
    if get_user_by_phone(db, cleaned_phone):
        errors.append("An account with this phone number already exists.")

    if errors:
        return templates.TemplateResponse(
            "register.html",
            {
                "request": request,
                "title": "Register | Farmer-to-Market",
                "page": "register",
                "error": " ".join(errors),
                "form_data": form_data,
            },
            status_code=status.HTTP_400_BAD_REQUEST,
        )

    try:
        user_data = UserCreate(
            full_name=full_name,
            email=email,
            phone=phone,
            password=password,
            password_confirm=password_confirm,
            role=UserRole(role),
        )
        user = create_user(db, user_data)

        # Auto-login after registration
        request.session["user_id"] = user.id
        request.session["user_name"] = user.full_name
        request.session["user_role"] = user.role.value
        request.session["user_email"] = user.email

        return RedirectResponse(url="/", status_code=status.HTTP_302_FOUND)

    except Exception as e:
        return templates.TemplateResponse(
            "register.html",
            {
                "request": request,
                "title": "Register | Farmer-to-Market",
                "page": "register",
                "error": f"Registration failed: {str(e)}",
                "form_data": form_data,
            },
            status_code=status.HTTP_400_BAD_REQUEST,
        )


@router.get("/logout")
async def logout(request: Request):
    request.session.clear()
    return RedirectResponse(url="/", status_code=status.HTTP_302_FOUND)
