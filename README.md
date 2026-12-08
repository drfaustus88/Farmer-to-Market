# Farmer-to-Market

**Connect small farmers in South Africa directly with restaurants, wholesalers and consumers.**

From Farm Gate to Table — Direct.

---

## Vision

Farmer-to-Market is a marketplace platform that reduces middlemen, improves farmer incomes, and gives buyers access to fresher, more traceable local produce across South Africa.

### Core Problems Solved
- Farmers struggle to find reliable buyers and fair prices
- Buyers (restaurants, wholesalers, retailers) struggle with consistent quality supply
- High post-harvest losses for smallholder farmers
- Lack of transparency in pricing and availability

---

## Tech Stack (Portfolio Focus)

| Layer        | Technology              | Why |
|--------------|-------------------------|-----|
| Backend      | **Python** (FastAPI)    | Clean, modern, excellent performance |
| Templates    | Jinja2                  | Server-side HTML rendering |
| Frontend     | **HTML + CSS**          | Semantic, accessible, portfolio-friendly |
| Styling      | `style.css`             | Custom, modern, mobile-first |
| Database     | SQLite → PostgreSQL     | Simple start, production ready |
| Auth         | Session + JWT (later)   | Secure and simple |

**Dominant languages**: Python, HTML, CSS  
Light JavaScript only when necessary.

---

## Project Structure

```
Farmer-to-Market/
├── app/
│   ├── __init__.py
│   ├── main.py                 # FastAPI application entry
│   ├── config.py
│   ├── database.py
│   ├── models/                 # SQLAlchemy models
│   ├── schemas/                # Pydantic schemas
│   ├── routers/                # API + page routes
│   ├── services/               # Business logic
│   └── templates/              # Jinja2 HTML templates
│       ├── base.html
│       ├── index.html
│       ├── about.html
│       └── ...
├── static/
│   ├── css/
│   │   └── style.css           # Main stylesheet
│   ├── js/
│   │   └── main.js             # Minimal vanilla JS
│   └── images/
├── docs/
│   ├── roadmap.md
│   └── architecture.md
├── requirements.txt
├── .gitignore
└── README.md
```

---

## Roadmap

### Phase 0 – Foundation (Current)
- [x] Project structure
- [x] Base FastAPI app + Jinja2
- [x] Clean HTML templates + professional CSS
- [x] Home, About, Login, Register pages
- [ ] Basic database models

### Phase 1 – MVP Core
- User authentication (email + phone OTP later)
- Role-based registration (Farmer / Buyer)
- Farmer profile + product listings
- Product browsing & search (by province, category, price)
- Simple order placement
- Basic messaging between farmer and buyer

### Phase 2 – Marketplace Features
- Order status tracking
- Ratings & reviews
- Notifications (WhatsApp / SMS)
- Inventory management
- Admin moderation tools

### Phase 3 – Growth
- Subscription tiers
- Payment integration (PayFast / Ozow)
- Delivery / collection options
- Multi-language support
- Analytics dashboards

---

## Getting Started

```bash
# Clone the repository
git clone https://github.com/drfaustus88/Farmer-to-Market.git
cd Farmer-to-Market

# Create virtual environment
python -m venv venv
source venv/bin/activate        # Linux/Mac
# venv\Scripts\activate         # Windows

# Install dependencies
pip install -r requirements.txt

# Run the application
uvicorn app.main:app --reload
```

Visit: [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## South Africa Focus

- Currency: South African Rand (ZAR)
- Provinces and major agricultural regions
- Common produce categories relevant to SA
- Mobile-first design (many users on Android)
- Phone-first authentication planned
- WhatsApp notification support planned

---

## License

MIT License – feel free to use and adapt.
