# Farmer-to-Market – Architecture

## Overview

Server-side rendered application using **Python (FastAPI)** + **HTML/CSS**.

This architecture prioritises:
- Clean, semantic HTML
- Maintainable CSS
- Strong Python backend skills
- Simplicity suitable for a strong portfolio project

---

## High-Level Architecture

```
Browser
   │
   ▼
FastAPI (Python)
   ├── Page Routes (Jinja2 HTML)
   ├── API Routes (JSON – future mobile)
   ├── Business Logic (services)
   └── Database (SQLAlchemy)
          │
          ▼
       SQLite / PostgreSQL
```

Static files (CSS, images, minimal JS) are served from `/static`.

---

## Directory Responsibilities

- `app/main.py` → Application entry point and router registration
- `app/routers/` → Page routes and API endpoints
- `app/models/` → Database models (SQLAlchemy)
- `app/schemas/` → Pydantic validation models
- `app/services/` → Business logic (keep routers thin)
- `app/templates/` → All HTML files (Jinja2)
- `static/css/style.css` → Main stylesheet
- `static/js/` → Minimal vanilla JavaScript

---

## Key Design Decisions

1. **Server-side rendering**  
   HTML is generated on the server. This keeps the frontend simple and demonstrates strong HTML/CSS skills.

2. **FastAPI + Jinja2**  
   FastAPI gives modern Python practices, automatic docs, and excellent performance while still allowing classic template rendering.

3. **CSS-first frontend**  
   All major styling lives in one well-organised `style.css` file. CSS variables are used for theming and consistency.

4. **Progressive enhancement**  
   Core functionality works without JavaScript. Light JS is added only for better UX (modals, form validation feedback, etc.).

5. **South Africa ready**  
   Currency in ZAR, province-based filtering, mobile-first layout, and planned phone/WhatsApp support.

---

## Future Extensions

- Separate API layer for a future mobile app
- Redis for caching and background tasks
- Object storage for product images
- Celery / ARQ for notifications and heavy jobs
