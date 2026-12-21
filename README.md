# Mimiano Beauty World

A Django backend for a small online beauty store.

The idea comes from a real situation: a small business that sells its products
over WhatsApp. Every sale means answering the same questions, sending the same
product photos and keeping track of orders in a chat. This project is my attempt
at replacing that with a simple storefront where customers can browse products
and place orders themselves.

I started it to learn Django, and it is still in progress. The sections below
say what works today and what is planned.

## What works today

- Registration with email, name, phone number and password. Passwords are checked
  with Django's password validators.
- Login and logout using email and password.
- A dashboard page that requires login.
- A `Category` model, registered in the Django admin.

## Planned

- [ ] Products with prices, stock and categories
- [ ] Product list, search and detail pages
- [ ] Placing an order, with a stock check and an atomic stock update
- [ ] A "my orders" page for customers
- [ ] Tests for each of the above

Payments, multiple vendors, reviews and wishlists are deliberately out of scope.

## Quickstart

Requires Python 3.10 or newer.

```bash
git clone <repository-url>
cd mimiano-beauty-world
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env             # Windows: copy .env.example .env
python manage.py migrate
python manage.py createsuperuser # optional, for /admin/
python manage.py runserver
```

Then open http://127.0.0.1:8000/auth/register/ to create an account.

`.env` only needs a `SECRET_KEY`. The placeholder in `.env.example` is fine for
local use.

## Project layout

```text
apps/
  users/      custom user model and manager, forms, services, views, urls
  products/   Category model (more coming)
mbw_project/
  settings/   base.py (shared) and local.py (development)
templates/    base layouts, sign-in, sign-up, dashboard
static/       compiled CSS
```

Where to look first:

- `apps/users/models.py` and `apps/users/managers.py` for the custom user model
- `apps/users/forms.py` for validation on registration and login
- `apps/users/services.py` for the registration logic

## Design notes

- **Custom user model.** Users log in with their email instead of a username.
  Django's `AbstractUser` still requires a username, so the manager fills it with
  a random value when a user is created.
- **Business logic outside views.** Views handle the request and response, and
  logic such as creating a user lives in `services.py`, so it can be reused and
  tested without going through a view.
- **Settings split by environment.** `base.py` holds shared settings and
  `local.py` holds development-only ones. The secret key is read from the
  environment and is never committed.
- **SQLite for development.** A production deployment would use PostgreSQL.

## How this was built

<!-- Fill this in honestly, in your own words. For example: which parts you wrote
yourself, which tutorials or docs you followed, and where you used AI assistance
and for what. MLH asks for this. -->

## Tech

Python, Django 5.2, SQLite, Bootstrap 5 (loaded from a CDN).
