# Django Roadmap: Beginner to Intermediate

**Goal:** Go from basic Django knowledge to building, securing and deploying a full-stack app (Django + DRF + React).
**Total time:** ~12 weeks (about 2 to 3 hours per day).
**Rule:** Every phase ends with a project. No project means the phase is not done.

> Skip or speed through anything you already know. Spend the saved time on Phases 7 to 10, which are what interviewers care about.

---

## Phase 0: Prerequisites Check (3 to 4 days)

- Python refresher: functions, classes, `*args/**kwargs`, list/dict comprehensions, decorators (basic), exceptions
- Virtual environments (`python -m venv venv`, activate, `pip install`, `pip freeze > requirements.txt`)
- Git basics: init, add, commit, branch, push to GitHub, `.gitignore` for Python/Django
- How the web works: HTTP, request vs response, methods (GET/POST/PUT/DELETE), status codes, headers, cookies, sessions
- Client-server idea: what a backend does and what a database does

**Tasks:**
- [ ] Create a venv, install Django, push an empty repo to GitHub
- [ ] Write a Python script with a class and a decorator
- [ ] Explain the request-response cycle in your own words (write 5 lines)

**Mini project:** CLI contact book in Python (add, search, delete, save to JSON)

---

## Phase 1: Django Core Basics (1 week)

- What Django is, MVT architecture (Model, View, Template) and how it differs from MVC
- `django-admin startproject` vs `python manage.py startapp`
- Project structure: `manage.py`, `settings.py`, `urls.py`, `wsgi.py`, `asgi.py`
- Project vs app (why many apps in one project)
- Registering apps in `INSTALLED_APPS`
- `runserver`, ports, `DEBUG`, `ALLOWED_HOSTS`
- URL routing: `path()`, `include()`, URL parameters (`<int:id>`), named URLs
- Function-based views: `HttpResponse`, `JsonResponse`, `request` object (`GET`, `POST`, `method`, `headers`)
- Environment variables with `python-decouple` or `django-environ` (hide `SECRET_KEY`)

**Tasks:**
- [ ] Create a project with 2 apps (`core`, `blog`)
- [ ] Write 5 views that return plain text, HTML string, and JSON
- [ ] Use URL parameters: `/post/5/`, `/user/sujith/`
- [ ] Move `SECRET_KEY` and `DEBUG` into a `.env` file

**Projects:**
1. "Hello Django" site with Home, About, Contact routes
2. Simple JSON API without DRF (`/api/time/`, `/api/greet/<name>/`)

---

## Phase 2: Templates and Static Files (1 week)

- Django Template Language (DTL): `{{ variable }}`, `{% if %}`, `{% for %}`, filters (`date`, `default`, `truncatewords`)
- Template inheritance: `base.html`, `{% extends %}`, `{% block %}`, `{% include %}`
- Passing context from views with `render()`
- Static files: `STATIC_URL`, `STATICFILES_DIRS`, `{% load static %}`
- Linking CSS/JS/images, using Bootstrap or Tailwind (CDN is fine to start)
- `{% url 'name' %}` instead of hardcoded links
- Custom 404 page

**Tasks:**
- [ ] Build `base.html` with navbar and footer, extend it in 3 pages
- [ ] Render a list of items passed from a view (hardcoded list first)
- [ ] Add custom CSS and an image through static files
- [ ] Create a custom 404 template

**Projects:**
1. Personal portfolio site (Home, Projects, Contact), static data only
2. Recipe listing site with hardcoded data, using template inheritance

---

## Phase 3: Models and ORM Basics (1.5 to 2 weeks)

- What an ORM is, SQLite for development
- Defining models: `CharField`, `TextField`, `IntegerField`, `BooleanField`, `DateTimeField`, `ImageField`, `SlugField`
- Field options: `null`, `blank`, `default`, `choices`, `unique`, `auto_now_add`
- Migrations: `makemigrations`, `migrate`, `showmigrations`, `sqlmigrate`
- Django shell: `python manage.py shell`
- CRUD with the ORM: `create`, `get`, `filter`, `exclude`, `all`, `update`, `delete`, `save()`
- Lookups: `__contains`, `__icontains`, `__gt`, `__lte`, `__in`, `__startswith`
- Ordering, slicing, `count()`, `exists()`, `first()`, `last()`
- `Q` objects (OR queries), `F` expressions
- `__str__` and `Meta` class (ordering, verbose names)
- Django Admin: `createsuperuser`, `ModelAdmin`, `list_display`, `search_fields`, `list_filter`
- Connecting views to the DB (replace hardcoded data with real queries)
- Detail pages with `get_object_or_404`

**Tasks:**
- [ ] Create 3 models and run migrations
- [ ] Insert 20 records using the shell and the admin
- [ ] Write 15 different ORM queries in the shell (keep a notes file)
- [ ] Customize admin with `list_display`, search, filters
- [ ] Build list and detail pages from the DB

**Projects:**
1. Blog (Post model, list page, detail page by slug)
2. Movie/Book catalog with search by title and filter by genre

---

## Phase 4: Relationships and Smarter Queries (1 week)

- `ForeignKey` (one-to-many), `on_delete` options (`CASCADE`, `SET_NULL`, `PROTECT`)
- `OneToOneField` (profile pattern)
- `ManyToManyField` (tags, categories)
- `related_name` and reverse lookups (`post.comment_set`)
- Querying across relations (`filter(author__username='x')`)
- Aggregation: `Count`, `Sum`, `Avg`, `Max`, `annotate()`, `aggregate()`
- The N+1 query problem: `select_related`, `prefetch_related`
- Inspecting queries (`connection.queries`, Django Debug Toolbar)
- Pagination: `Paginator` and page navigation in templates
- Model managers and custom QuerySets (basic)

**Tasks:**
- [ ] Add `Category` (FK), `Tag` (M2M) and `Comment` (FK) to the blog
- [ ] Show "posts per category" count using `annotate`
- [ ] Install Django Debug Toolbar and fix one N+1 issue
- [ ] Paginate the post list (5 per page)

**Projects:**
1. Blog v2 with categories, tags, comments, pagination
2. Library management (Book, Author, Member, BorrowRecord) with admin and list/detail views

---

## Phase 5: Forms and Class-Based Views (1 week)

- HTML forms and CSRF protection (`{% csrf_token %}`)
- Django `Form` vs `ModelForm`
- Validation: field validators, `clean_<field>()`, `clean()`
- Rendering forms (`{{ form.as_p }}`, then manual rendering with Bootstrap/Tailwind classes)
- Handling GET vs POST, redirect after POST (PRG pattern)
- Django `messages` framework (success/error flash messages)
- Class-based views: `View`, `TemplateView`, `ListView`, `DetailView`, `CreateView`, `UpdateView`, `DeleteView`
- When to use FBV vs CBV
- File uploads and `MEDIA_ROOT` / `MEDIA_URL`

**Tasks:**
- [ ] Create a contact form with validation and a success message
- [ ] Convert 3 of your function views into class-based views
- [ ] Add create, edit, delete for posts using CBVs
- [ ] Add image upload to the post model

**Projects:**
1. Full CRUD Blog (create, edit, delete, image upload, messages)
2. Event registration form app with custom validation (no duplicate emails, date must be in the future)

---

## Phase 6: Authentication and Authorization (1 week)

- Built-in `User` model and `django.contrib.auth`
- Login, logout, password change/reset (built-in views and templates)
- Registration with `UserCreationForm` (customize it)
- `@login_required`, `LoginRequiredMixin`, `UserPassesTestMixin`
- Permissions and groups (basic)
- **Custom user model** (`AbstractUser`), set up early in a new project
- User profile with `OneToOneField` and signals (basic `post_save`)
- Sessions and cookies: how login actually works
- Restricting actions: only the author can edit or delete their post

**Tasks:**
- [ ] Add register, login, logout pages to the blog
- [ ] Protect create/edit/delete views, and allow only the owner to modify
- [ ] Create a fresh project with a custom user model (email as login)
- [ ] Build a profile page with avatar upload

**Projects:**
1. Blog v3 with user accounts, ownership rules, profiles
2. Expense Tracker (each user sees only their own expenses, category totals, monthly summary)

---

## Phase 7: Django REST Framework (2 weeks)

- REST principles: resources, HTTP verbs, status codes, statelessness
- Installing DRF, the browsable API
- Serializers: `Serializer` vs `ModelSerializer`, validation, nested serializers, `SerializerMethodField`
- Function-based API views with `@api_view`
- Class-based: `APIView`, generic views (`ListCreateAPIView`, `RetrieveUpdateDestroyAPIView`)
- `ViewSet`, `ModelViewSet`, routers
- Filtering, searching, ordering (`django-filter`, `SearchFilter`, `OrderingFilter`)
- Pagination (`PageNumberPagination`, `LimitOffsetPagination`)
- Permissions: `IsAuthenticated`, `IsAdminUser`, custom permission classes (`IsOwner`)
- Handling errors and returning proper status codes
- Testing endpoints with Postman or Thunder Client
- API docs with `drf-spectacular` (Swagger UI)

**Tasks:**
- [ ] Convert the blog or expense tracker into a REST API
- [ ] Build endpoints: list, create, retrieve, update, delete
- [ ] Add search, filter, ordering and pagination
- [ ] Write a custom `IsOwner` permission
- [ ] Generate Swagger docs and test through the UI
- [ ] Save a Postman collection and commit it to the repo

**Projects:**
1. Todo/Task API with users, priorities, due dates, filtering
2. Blog REST API (posts, comments, likes) with nested comments and owner-only edits

---

## Phase 8: JWT Auth and CORS (1 week)

- Session vs token authentication (when to use which)
- `djangorestframework-simplejwt`: access and refresh tokens, token lifetimes
- Endpoints: register, login (token obtain), refresh, logout (blacklist)
- Protecting views with JWT, sending the `Authorization: Bearer <token>` header
- Custom token claims (add username/email to the token)
- Password reset flow via API (basic)
- CORS: why browsers block cross-origin requests, `django-cors-headers`, allowed origins
- Basic security: never commit secrets, rate limiting with DRF throttling

**Tasks:**
- [ ] Add JWT login/register/refresh to your API
- [ ] Test protected endpoints with and without a token
- [ ] Configure CORS for `http://localhost:5173` (Vite)
- [ ] Add throttling (for example 100 requests/hour for anonymous users)

**Project:**
- Authenticated Notes API: register, login, CRUD notes per user, JWT-protected

---

## Phase 9: Testing, Settings and Deployment Basics (1 week)

- Testing basics: Django `TestCase`, test client, DRF `APITestCase`
- What to test: models, views, API endpoints, permissions
- `pytest-django` (optional but good for resumes)
- Settings split: `base.py`, `dev.py`, `prod.py` (or env-based config)
- PostgreSQL instead of SQLite (`psycopg2`, `DATABASE_URL`)
- Static files in production: `collectstatic`, WhiteNoise
- `gunicorn` and a `Procfile` or equivalent
- Deploy backend on Render or Railway, with environment variables
- Logging basics, `DEBUG=False` behavior, `ALLOWED_HOSTS`

**Tasks:**
- [ ] Write at least 10 tests for the Notes API (auth, CRUD, permissions)
- [ ] Switch the project to PostgreSQL locally
- [ ] Deploy the Notes API and test it from Postman using the live URL
- [ ] Write a proper README (setup steps, endpoints, env variables)

**Project:**
- Deploy the Notes API live with Swagger docs available

---

## Phase 10: Capstone, Django + React Full-Stack (2 weeks)

Pick ONE real-world idea. Good options: **Job Application Tracker**, **Expense Tracker with charts**, **Mini Project Management tool**, **Bookmark Manager**. No basic to-do clones.

**Backend (Django + DRF):**
- Custom user model, JWT auth
- At least 3 related models (for example User, Application, Company, Note)
- CRUD APIs with filtering, search, pagination
- Owner-only permissions
- Swagger docs, tests, PostgreSQL

**Frontend (React):**
- Login/register pages, protected routes
- Axios with interceptors (attach token, auto-refresh on 401)
- Full CRUD from the UI
- Loading states, error handling, form validation
- Responsive layout with Tailwind

**Deployment and polish:**
- Backend on Render/Railway, frontend on Vercel/Netlify
- Environment variables and CORS configured for production
- README with screenshots, architecture overview, live links, setup guide
- Add the project and live link to your resume and GitHub profile

**Tasks:**
- [ ] Write a one-page plan: features, models, endpoints (before coding)
- [ ] Build the backend first and test everything in Postman
- [ ] Connect the frontend one feature at a time
- [ ] Deploy and test from a different device
- [ ] Record a 2-minute demo explaining how the app works (you will use this in interviews)

---

## Daily Routine (suggested)

| Block | What |
|---|---|
| 30 to 45 min | DSA (non-negotiable) |
| 1.5 to 2 hrs | Django learning and building |
| 20 to 30 min | Notes: write what you learned and what broke |

## Pacing Summary

| Phase | Topic | Time |
|---|---|---|
| 0 | Prerequisites | 3 to 4 days |
| 1 | Core Django | 1 week |
| 2 | Templates and Static | 1 week |
| 3 | Models and ORM | 1.5 to 2 weeks |
| 4 | Relationships and Queries | 1 week |
| 5 | Forms and CBVs | 1 week |
| 6 | Auth | 1 week |
| 7 | DRF | 2 weeks |
| 8 | JWT and CORS | 1 week |
| 9 | Testing and Deployment | 1 week |
| 10 | Capstone | 2 weeks |

## Interview-Level Checklist (after finishing)

- [ ] Explain the MVT flow and the request-response cycle in Django
- [ ] Explain migrations and what happens when you run `migrate`
- [ ] Explain `select_related` vs `prefetch_related`
- [ ] Explain FBV vs CBV and when to use each
- [ ] Explain session auth vs JWT and the trade-offs
- [ ] Explain serializers, viewsets and permissions in DRF
- [ ] Explain CORS and why it exists
- [ ] Walk through your capstone: models, endpoints, auth flow, deployment

## Rules

1. Don't just watch tutorials. Type the code, break it, fix it.
2. Commit to GitHub daily, because a green contribution graph helps in interviews.
3. Don't skip projects, since they are the proof you can do it.
4. If you are stuck for more than 45 minutes, read the docs, then ask.
5. Official docs (docs.djangoproject.com, django-rest-framework.org) are your main reference.
