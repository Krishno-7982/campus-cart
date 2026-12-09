# Campus Cart

A marketplace where NIT Meghalaya students can buy and sell used items within their campus community. Built with FastAPI, PostgreSQL and a plain HTML, CSS and JavaScript frontend.

## Features

- Register and log in with JWT authentication (passwords hashed with Argon2)
- Email verification with a signed, expiring link; only verified students can post listings
- Optional college-email restriction (set `ALLOWED_EMAIL_DOMAIN`)
- Create, edit, delete and mark listings as sold, with ownership checks (only the seller can modify a listing)
- Image upload (JPEG, PNG, WebP, max 5 MB each, max 5 per listing)
- Drag-and-drop photo uploads with image previews on the post listing form
- Browse with search, category, price and condition filters, plus pagination
- Frontend pages for browsing listings, viewing listing details, registering, logging in, posting listings and managing your listings
- Report suspicious listings from the listing detail page (one report per user per listing)
- Contact sellers of available listings through WhatsApp
- Rate limiting on register and login
- Database migrations with Alembic
- Automated tests with pytest

## Tech stack

| Technology | Purpose |
|---|---|
| FastAPI | REST API framework |
| PostgreSQL | Database |
| SQLAlchemy | ORM |
| Alembic | Database migrations |
| PyJWT, pwdlib | Authentication and password hashing |
| fastapi-mail | Verification emails |
| SlowAPI | Rate limiting |
| pytest | Automated tests |
| HTML, CSS, JavaScript | Frontend (no framework) |

## Project structure

```text
campus-cart/
├── app/            # config, db, models, auth helper, mail, limiter, storage, seed
├── user/           # routers, controller, dtos
├── listing/        # routers, controller, dtos
├── frontend/       # HTML pages, style.css, common.js and one script per page
├── alembic/        # database migrations
├── tests/          # pytest tests
├── docs/           # screenshots used in this README
├── uploads/        # uploaded images (git-ignored)
├── main.py
├── alembic.ini
├── pytest.ini
├── requirements.txt
└── .env.example
```

## Getting started

### 1. Clone the repository

```bash
git clone https://github.com/Krishno-7982/campus-cart.git
cd campus-cart
```

### 2. Create and activate a virtual environment

```bash
python -m venv env
```

Windows (PowerShell):

```powershell
./env/Scripts/activate
```

Linux/macOS:

```bash
source env/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create the database

```sql
CREATE DATABASE campus_cart;
```

### 5. Configure environment variables

Copy the example file and fill in your own values:

```bash
copy .env.example .env      # Windows
cp .env.example .env        # Linux/macOS
```

Notes:

- Generate a `SECRET_KEY` with:
  `python -c "import secrets; print(secrets.token_hex(32))"`
- `MAIL_PASSWORD` must be a Gmail **App Password** (requires 2-Step Verification), not your normal password.
- Leave `ALLOWED_EMAIL_DOMAIN` empty during development. Set it to your college domain (for example `nitm.ac.in`) to restrict signups.
- Real environment variables override values in `.env`. If a setting seems to be ignored, check that no environment variable with the same name is set.
- Cloudinary settings are optional in development. If set, images are stored on Cloudinary. If empty, they're saved to `uploads/`.

### 6. Create the tables

```bash
alembic upgrade head
```

The default categories are added automatically the first time the server starts.

### 7. Start the server

```bash
uvicorn main:app --reload
```

- API: http://127.0.0.1:8000
- Swagger UI: http://127.0.0.1:8000/docs

To call protected routes in Swagger, log in with `POST /user/login`, click **Authorize**, and paste the `access_token`.

Then see the [Frontend](#frontend) section below to open the website.

### Changing the database schema

After editing a model in `app/models.py`, generate and apply a migration:

```bash
alembic revision --autogenerate -m "describe the change"
alembic upgrade head
```

Always read the generated file in `alembic/versions/` before applying it.

## Frontend

1. Start the backend from the project root and keep it running:

   ```bash
   uvicorn main:app --reload
   ```

2. In VS Code, install the **Live Server** extension, open `frontend/index.html`, and choose **Open with Live Server**. The site opens at `http://127.0.0.1:5500/frontend/index.html`.

3. The backend only accepts requests from `http://127.0.0.1:5500` and `http://localhost:5500` (the CORS list in `main.py`). If you serve the frontend from another address, add it there.

4. The backend address is the `API` constant in `frontend/common.js`. Change it if the backend runs somewhere else.

| Page | Purpose |
|---|---|
| `index.html` | Browse, search and filter by category |
| `listing.html?id=...` | Listing details, photos, contact and report |
| `post.html` | Post a listing with photos (login required) |
| `mylistings.html` | Mark your listings sold or delete them (login required) |
| `login.html`, `register.html` | Sign in and create an account |

## Try it out

1. Open the site and register an account.
2. Open the verification link from the email. (During development you can also run `UPDATE users SET is_verified = true WHERE email = 'you@example.com';` in the database.)
3. Log in, then use **Post listing** to add an item with photos.
4. Create a second account to browse, contact and report listings as a buyer.

## Running the tests

1. Create a separate test database:

   ```sql
   CREATE DATABASE campus_cart_test;
   ```

2. Set `TEST_DATABASE_URL` in `.env`. The URL must contain the word `test`; the tests refuse to run otherwise, so your real data is never wiped.

3. Run:

   ```bash
   pytest -v
   ```

The tests use the test database, fake the email sender, and disable rate limiting.

## API overview

| Method | Endpoint | Description | Login required |
|---|---|---|---|
| POST | `/user/register` | Register and receive a verification email (3/min) | No |
| GET | `/user/verify?token=...` | Verify email address | No |
| POST | `/user/login` | Log in and receive a JWT (5/min) | No |
| GET | `/user/me` | Current user's profile | Yes |
| GET | `/categories/` | List categories | No |
| GET | `/listings/` | Browse available listings. Query params: `q`, `category_id`, `min_price`, `max_price`, `condition`, `skip`, `limit` | No |
| GET | `/listings/me` | Your own listings, including sold ones | Yes |
| GET | `/listings/{id}` | One listing | No |
| POST | `/listings/` | Create a listing (verified users only) | Yes |
| PATCH | `/listings/{id}` | Edit your listing | Yes |
| PATCH | `/listings/{id}/sold` | Mark your listing as sold | Yes |
| DELETE | `/listings/{id}` | Delete your listing | Yes |
| POST | `/listings/{id}/images` | Upload an image (max 5 per listing) | Yes |
| POST | `/listings/{id}/report` | Report a listing | Yes |

Uploaded images are served from `/uploads/<filename>`.

## Screenshots

### Home page
![Home page](docs/home.png)

### Post listing with photo previews
![Post listing form with photo previews](docs/posting.png)

### My listings
![My listings](docs/userListing.png)

### Open sidebar
![Open sidebar](docs/sidebar.png)

### API documentation
![API docs](docs/swagger.png)

## Security

- Passwords are hashed with Argon2; hashes are never returned by the API.
- JWTs carry a `purpose` claim, so a verification token cannot be used to log in and vice versa.
- Ownership checks return 403 when a user modifies someone else's listing.
- Uploads are validated by type and size and saved under random filenames.
- Rate limiting on register and login.
- The frontend renders user-written text with `textContent`, so a listing title cannot inject HTML or scripts (XSS).
- Secrets live in `.env`, which is git-ignored.

## Known limitations

- Seller phone numbers are visible to anyone who opens a listing, including visitors who are not logged in. A login gate is planned.
- Without Cloudinary configured, uploaded images are stored on the local disk, which does not survive redeploys on most hosting platforms.
- The verification link in the email points to `http://127.0.0.1:8000`, so it only works on the machine running the backend. It needs a `BASE_URL` setting before deployment.
- The access token is kept in `localStorage` and lasts 60 minutes; there is no refresh token yet.
- `BASE_URL` is the public address of the backend (used in verification emails), and `CORS_ORIGINS` lists the frontend addresses allowed to call the API.

## Roadmap

- Hide seller phone numbers from logged-out visitors
- Sorting (newest, price low to high, price high to low), card badges and loading skeletons
- Real-time buyer-seller chat with WebSockets
- Price suggestion using machine learning
- Recommendations for similar items

## Author

Built by Krishno Das as a student project for the NIT Meghalaya community.