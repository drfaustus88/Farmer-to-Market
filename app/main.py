from fastapi import FastAPI, Request, Depends, Query
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse
from starlette.middleware.sessions import SessionMiddleware
from sqlalchemy.orm import Session

from app.config import get_settings
from app.database import init_db, get_db
from app.routers import auth, farmer
from app.services.product import get_public_products

settings = get_settings()

app = FastAPI(
    title="Farmer-to-Market",
    description="Connecting South African farmers directly with buyers",
    version="0.4.0"
)

# Session middleware
app.add_middleware(
    SessionMiddleware,
    secret_key=settings.SECRET_KEY,
    max_age=settings.SESSION_MAX_AGE,
    same_site="lax",
)

# Static files
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="app/templates")

# Routers
app.include_router(auth.router)
app.include_router(farmer.router)


@app.on_event("startup")
def on_startup():
    init_db()


def get_current_user(request: Request):
    user_id = request.session.get("user_id")
    if not user_id:
        return None
    return {
        "id": user_id,
        "name": request.session.get("user_name"),
        "role": request.session.get("user_role"),
        "email": request.session.get("user_email"),
    }


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "title": "Farmer-to-Market | From Farm Gate to Table",
            "page": "home",
            "user": get_current_user(request),
        }
    )


@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    return templates.TemplateResponse(
        "about.html",
        {
            "request": request,
            "title": "About | Farmer-to-Market",
            "page": "about",
            "user": get_current_user(request),
        }
    )


@app.get("/farmers", response_class=HTMLResponse)
async def farmers(
    request: Request,
    province: str | None = Query(None),
    category: str | None = Query(None),
    search: str | None = Query(None),
    db: Session = Depends(get_db),
):
    products = get_public_products(
        db,
        province=province,
        category=category,
        search=search,
    )

    return templates.TemplateResponse(
        "farmers.html",
        {
            "request": request,
            "title": "Find Produce | Farmer-to-Market",
            "page": "farmers",
            "user": get_current_user(request),
            "products": products,
            "filters": {
                "province": province or "",
                "category": category or "",
                "search": search or "",
            },
        }
    )
