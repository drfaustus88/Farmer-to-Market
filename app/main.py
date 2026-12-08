from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

app = FastAPI(
    title="Farmer-to-Market",
    description="Connecting South African farmers directly with buyers",
    version="0.1.0"
)

# Mount static files (CSS, JS, images)
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates
templates = Jinja2Templates(directory="app/templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Home page"""
    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "title": "Farmer-to-Market | From Farm Gate to Table",
            "page": "home"
        }
    )


@app.get("/about", response_class=HTMLResponse)
async def about(request: Request):
    """About page"""
    return templates.TemplateResponse(
        "about.html",
        {
            "request": request,
            "title": "About | Farmer-to-Market",
            "page": "about"
        }
    )


@app.get("/login", response_class=HTMLResponse)
async def login(request: Request):
    """Login page"""
    return templates.TemplateResponse(
        "login.html",
        {
            "request": request,
            "title": "Login | Farmer-to-Market",
            "page": "login"
        }
    )


@app.get("/register", response_class=HTMLResponse)
async def register(request: Request):
    """Registration page"""
    return templates.TemplateResponse(
        "register.html",
        {
            "request": request,
            "title": "Register | Farmer-to-Market",
            "page": "register"
        }
    )


@app.get("/farmers", response_class=HTMLResponse)
async def farmers(request: Request):
    """Browse farmers / products (placeholder)"""
    return templates.TemplateResponse(
        "farmers.html",
        {
            "request": request,
            "title": "Find Produce | Farmer-to-Market",
            "page": "farmers"
        }
    )
