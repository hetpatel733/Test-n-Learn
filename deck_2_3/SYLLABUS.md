# Inventory Management System — Combined Learning Syllabus

**Zignuts Web Development Journey | Deck 2 + Deck 3**

## Objective

Learn Python backend development by progressively building one Inventory Management System (IMS). Keep the frontend limited to basic HTML, CSS, forms and tables. The project is a learning exercise, not a production or showcase application.

### References

- **D2:** Deck 02 — *Django vs DRF vs FastAPI* (7 pages): architecture, folder structure and side-by-side implementation comparisons.
- **D3:** Deck 03 — *The Python Web Development Learning Path* (8 pages): four modules and fourteen submodules, covering 181+ concepts as described by the deck.
- Page numbers below refer to the uploaded PDFs. Related concepts are grouped where useful; this checklist's item count need not equal the deck's concept count.

### How to track progress

- `[ ]` = not yet verified; `[x]` = learned, practiced and verified.
- Mark a concept complete only when you can explain its purpose, use it in an inventory-related example (or a small focused experiment), and explain the result or verify it with a test.
- For alternatives (e.g. Redis vs Memcached), explicitly practice or compare each named option; do not treat learning one as covering both automatically.
- Record the date, evidence (file, test or commit), and any remaining doubts in the learning log after each session.
- All items start unchecked because the existing project files and prior mastery have not been verified. Review known Python topics quickly rather than repeating them unnecessarily.
- The framework comparison checklist is a second-pass audit, not a requirement to build duplicate features again.

### Working structure

```text
Test-n-Learn/
├── deck_2_3/
│   ├── python_basics/       # Add when beginning Python practice
│   ├── inventory_manage/   # Django project + DRF (proposed use)
│   ├── fastapitest/        # FastAPI implementation of the same domain
│   ├── SYLLABUS.md         # This tracker
│   └── README.md          # Setup and project documentation
├── .gitignore
└── README.md
```

Use UV for our actual environments. Study the other environment tools from the decks in small experiments. Django and DRF share a project and database; FastAPI initially uses a separate database with equivalent inventory data. This is one learning project with two framework implementations, not a requirement to build microservices or connect both servers. Start with SQLite and use a separate database exercise when practicing other drivers. Do not create files or services before they are needed.

### Phase index

| Phase | Learning goal | Sources |
| --- | --- | --- |
| 0 | Core Python and inventory CLI | D3 pp. 1–2 |
| 1 | Django foundations, models, forms and templates | D3 pp. 2–4; D2 pp. 1–4 |
| 2 | Advanced Django and core services | D3 pp. 4–5; D2 pp. 4–7 |
| 3 | Django REST Framework | D3 pp. 5–6; D2 pp. 1–7 |
| 4 | FastAPI | D3 pp. 6–8; D2 pp. 1–7 |
| 5 | Cross-framework comparison and final audit | D2 pp. 1–7; D3 pp. 1–8 |

---

## Phase 0 — Core Python prerequisites for web backend

**Source:** D3 Module 00, pp. 1–2.
**Outcome:** A small terminal inventory utility that can manage products and persist data.

### 0.1 Python Basics

#### Introduction and setup

Practice: verify interpreter, create an isolated environment, and install a dependency in a scratch environment.

- [ ] P0-01 — Environment configuration: interpreter, editor and project directory.
- [ ] P0-02 — Virtual environments: `venv`.
- [ ] P0-03 — Virtual environments and dependency management: Poetry.
- [ ] P0-04 — Package installation using `pip`.
- [ ] P0-05 — UV workflow: `uv init`, `uv add`, `uv sync`, `uv run`, lockfile (project-specific addition).

#### Core concepts

Practice: represent a product's name, SKU, price, quantity and active status; accept input and print a summary.

- [ ] P0-06 — Variable declarations and assignment.
- [ ] P0-07 — Data types: `int`, `float`, `str`, `bool`, `None` and collection types.
- [ ] P0-08 — Type casting and conversion errors.
- [ ] P0-09 — Basic input and output: `input()` and `print()`.

#### Control flow

Practice: create a menu, classify low-stock products and exit the program cleanly.

- [ ] P0-10 — Conditional statements: `if`, `elif`, `else`.
- [ ] P0-11 — `for` loops.
- [ ] P0-12 — `while` loops.
- [ ] P0-13 — Loop control: `break`.
- [ ] P0-14 — Loop control: `continue`.
- [ ] P0-15 — Placeholder statement: `pass`.

### 0.2 Data Structures & Functional Programming

#### Data structures

Practice: hold product records, look up products by SKU, collect unique categories and filter stock.

- [ ] P0-16 — Lists.
- [ ] P0-17 — Tuples.
- [ ] P0-18 — Sets.
- [ ] P0-19 — Dictionaries.
- [ ] P0-20 — Collection operations: indexing, slicing, adding, removing, membership and common methods.
- [ ] P0-21 — List comprehensions.
- [ ] P0-22 — Dictionary comprehensions.
- [ ] P0-23 — Set comprehensions.

#### String manipulation

Practice: normalize product names, validate SKU format and format inventory summaries.

- [ ] P0-24 — String formatting with f-strings.
- [ ] P0-25 — String slicing.
- [ ] P0-26 — Regex basics using `re`.
- [ ] P0-27 — Common string methods: `strip`, `split`, `join`, `replace`, `upper`, `lower`.

#### Functions

Practice: extract add, find, update and remove operations; sort products by price or quantity.

- [ ] P0-28 — Function declarations, return values and docstrings.
- [ ] P0-29 — Positional and keyword arguments.
- [ ] P0-30 — Variable positional arguments (`*args`).
- [ ] P0-31 — Variable keyword arguments (`**kwargs`).
- [ ] P0-32 — Default parameters.
- [ ] P0-33 — Lambda functions.
- [ ] P0-34 — Local and global scope.

#### Error handling

Practice: reject invalid input, report missing products and prevent stock from becoming negative.

- [ ] P0-35 — Exception handling: `try`, `except`, `else`, `finally`.
- [ ] P0-36 — Raising exceptions using `raise`.
- [ ] P0-37 — Custom exception classes (e.g. `InsufficientStockError`).

### 0.3 Object-Oriented Programming (OOP) & I/O Operations

#### OOP principles

Practice: represent products as objects and encapsulate inventory operations.

- [ ] P0-38 — Classes.
- [ ] P0-39 — Objects and instances.
- [ ] P0-40 — Constructors: `__init__`.
- [ ] P0-41 — Instance methods.
- [ ] P0-42 — Class methods: `@classmethod`.
- [ ] P0-43 — Static methods: `@staticmethod`.

#### Advanced OOP

Practice: compare in-memory and file-backed inventory storage through a small common interface.

- [ ] P0-44 — Inheritance.
- [ ] P0-45 — Method overriding.
- [ ] P0-46 — Encapsulation.
- [ ] P0-47 — Polymorphism.
- [ ] P0-48 — Abstract base classes: `ABC`, `@abstractmethod`.

#### File and database connectivity

Practice: save and load inventory records, then execute parameterized SQL against a local practice database.

- [ ] P0-49 — Reading and writing files using `open()` and context managers.
- [ ] P0-50 — JSON parsing and persistence: `json.load`, `json.dump`.
- [ ] P0-51 — Raw SQL connectivity and CRUD without an ORM.
- [ ] P0-52 — MySQL drivers: compare `mysql-connector-python` and `pymysql` in a small exercise.
- [ ] P0-53 — PostgreSQL connectivity using `psycopg2` in a small exercise.

**Milestone:** A CLI can add, list, search, update and remove products, reject invalid data and reload saved records. Driver exercises can live separately from the CLI.

---

## Phase 1 — Django: Full-Stack Monolith & Core Mechanics

**Source:** D3 Module 01, pp. 2–4; D2 pp. 1–4.
**Outcome:** A basic inventory website backed by Django ORM, with HTML tables and forms.

### 1.1 Foundations & MVT Architecture

#### Architecture and environment setup

Practice: inspect existing files, start the development server and return a simple inventory response.

- [ ] P1-01 — Full-stack monolith, Model-View-Template (MVT) architecture and responsibilities.
- [ ] P1-02 — WSGI vs ASGI and server/execution layers.
- [ ] P1-03 — Django project initialization: `django-admin startproject`.
- [ ] P1-04 — App generation: `manage.py startapp` and project vs app distinction.
- [ ] P1-05 — Folder structure: `manage.py`, `settings.py`, `urls.py`, `wsgi.py`, `asgi.py`, app modules.
- [ ] P1-06 — Application settings: `INSTALLED_APPS`, database, middleware, templates, static files.
- [ ] P1-07 — Request/response flow through MVT.
- [ ] P1-08 — Minimal application setup and `runserver`.

#### URL routing

Practice: create product listing, product detail, SKU lookup and category routes.

- [ ] P1-09 — `path()` and built-in converters: `str`, `int`, `slug`, `uuid`, `path`.
- [ ] P1-10 — Custom path converters.
- [ ] P1-11 — Namespace routing with `include()` and `app_name`.
- [ ] P1-12 — Named URLs and reverse lookup.

#### Function-based views

Practice: display inventory data, return JSON, handle a search and process a submitted form.

- [ ] P1-13 — `HttpRequest` structure: method, GET/POST data, headers, user and body.
- [ ] P1-14 — `HttpResponse` and status codes.
- [ ] P1-15 — `JsonResponse`.
- [ ] P1-16 — Rendering templates with `render()` and context.
- [ ] P1-17 — HTTP method routing in function-based views (GET vs POST).
- [ ] P1-18 — Request parameters and payload parsing: query/path parameters, headers, form data and JSON body.

### 1.2 Models, Database & Admin Interface

#### Django ORM

Practice: define a Product with name, SKU, price, quantity and timestamps. Inspect the generated table.

- [ ] P1-19 — Model definition using `models.Model`.
- [ ] P1-20 — Field types: `CharField`, `IntegerField`, `DateTimeField`, plus suitable inventory fields such as `DecimalField`.
- [ ] P1-21 — Field options: `null`, `blank`, `default` and their differences.
- [ ] P1-22 — Create records: `objects.create()`.
- [ ] P1-23 — Read records: `all()`, `get()`, `filter()`.
- [ ] P1-24 — Update records: field assignment, `save()`, `update()`.
- [ ] P1-25 — Delete records: `delete()`.

#### Model relationships

Practice: associate products with categories and suppliers, and add a profile for each staff account when user models are ready.

- [ ] P1-26 — `ForeignKey` (one-to-many): Category to Product.
- [ ] P1-27 — `OneToOneField`: User to UserProfile.
- [ ] P1-28 — `ManyToManyField`: Product to Supplier.
- [ ] P1-29 — Reverse relationships and `related_name`.

#### Migration engine

Practice: add a field, inspect generated SQL and resolve a deliberate migration conflict on a practice branch.

- [ ] P1-30 — `makemigrations`.
- [ ] P1-31 — `migrate`.
- [ ] P1-32 — `showmigrations`.
- [ ] P1-33 — `sqlmigrate`.
- [ ] P1-34 — Resolving migration conflicts.

#### Django admin

Practice: manage product records through the built-in admin and display stock movements as related inline records.

- [ ] P1-35 — Model registration and admin access.
- [ ] P1-36 — Customize `list_display`.
- [ ] P1-37 — `list_filter`.
- [ ] P1-38 — `search_fields`.
- [ ] P1-39 — `readonly_fields`.
- [ ] P1-40 — Custom inline models.

### 1.3 Forms, Templates & Interactivity

#### Django templates

Practice: build a shared layout and basic product table with stock status, formatted price and minimal CSS.

- [ ] P1-41 — Django Template Language (DTL) syntax.
- [ ] P1-42 — Template variables and context.
- [ ] P1-43 — Template tags: `for`, `if`.
- [ ] P1-44 — Template filters.
- [ ] P1-45 — Template inheritance: `extends`, `block`.
- [ ] P1-46 — Static files management: `static` tag and `STATIC_URL`.

#### Django forms

Practice: create a search form, a product ModelForm and validated add/edit/delete workflows.

- [ ] P1-47 — `forms.Form` vs `forms.ModelForm`.
- [ ] P1-48 — Field validation, `is_valid()` and `cleaned_data`.
- [ ] P1-49 — Custom `clean_<fieldname>()` methods.
- [ ] P1-50 — Cross-field validation using `clean()` (D2).
- [ ] P1-51 — CSRF protection and `csrf_token`.

**Milestone:** Add, list, view, edit and delete inventory products with validated forms and minimal HTML. Category and supplier management can be developed incrementally.

**Sequencing note:** Inspect the existing Django migrations and decide on `AUTH_USER_MODEL` before initial migrations for a fresh project. The detailed authentication lessons are listed in Phase 2, but the model decision must be made early. Do not reset an existing database or delete migrations without checking their contents and history.

---

## Phase 2 — Advanced Django & Core Services

**Source:** D3 Module 01, pp. 4–5; D2 pp. 4–7.
**Outcome:** Improve the same inventory website with authentication, optimized queries and backend services.

### 2.1 Advanced ORM & Core Services

#### Advanced ORM

Practice: produce low-stock lists, category totals, average prices and query-efficient supplier details.

- [ ] P2-01 — QuerySet evaluation and lazy loading.
- [ ] P2-02 — `select_related` (SQL joins).
- [ ] P2-03 — `prefetch_related` (separate queries).
- [ ] P2-04 — Aggregation and annotation: `Count`, `Sum`, `Avg`.
- [ ] P2-05 — `Q` objects for complex AND/OR queries.
- [ ] P2-06 — `F` expressions for database-side field operations and stock updates.

#### Class-based views

Practice: refactor product pages incrementally and compare them with function-based views.

- [ ] P2-07 — `View`.
- [ ] P2-08 — `TemplateView`.
- [ ] P2-09 — `ListView`.
- [ ] P2-10 — `DetailView`.
- [ ] P2-11 — `CreateView`.
- [ ] P2-12 — `UpdateView`.
- [ ] P2-13 — `DeleteView`.
- [ ] P2-14 — Override `get_queryset()`.
- [ ] P2-15 — Override `get_context_data()`.

#### Authentication system

Practice: staff login/logout, protected product pages and administrative access. Compare custom user model approaches in a small isolated example if needed.

- [ ] P2-16 — Built-in `User` model and authentication concepts.
- [ ] P2-17 — Custom user model using `AbstractUser`.
- [ ] P2-18 — Custom user model using `AbstractBaseUser`; compare trade-offs.
- [ ] P2-19 — Login/logout views and session-based authentication.
- [ ] P2-20 — `@login_required` decorator.
- [ ] P2-21 — `LoginRequiredMixin`.

#### Sessions, middleware and signals

Practice: retain a staff display preference, record response timing and observe stock-change events.

- [ ] P2-22 — Session management: server-side state and session cookies.
- [ ] P2-23 — Custom middleware and request/response lifecycle (`__call__`, `process_request`, `process_response` patterns).
- [ ] P2-24 — Built-in signal: `pre_save`.
- [ ] P2-25 — Built-in signal: `post_save`.
- [ ] P2-26 — Built-in signal: `pre_delete`.
- [ ] P2-27 — Receiver handlers with `@receiver`.

#### Caching framework

Practice: cache a non-sensitive stock summary and invalidate it after an update. Compare backends in isolated configurations.

- [ ] P2-28 — Redis cache integration.
- [ ] P2-29 — Memcached cache integration.
- [ ] P2-30 — View-level caching with `cache_page`.
- [ ] P2-31 — Template fragment caching.
- [ ] P2-32 — Low-level cache API: `get`, `set`, `delete`.

#### Async execution and task queues

Practice: generate a report outside the request-response cycle and compare async views with a task worker.

- [ ] P2-33 — Django async views and async ORM operations; sync/async boundaries (D2).
- [ ] P2-34 — Celery task execution and worker lifecycle.
- [ ] P2-35 — Redis and RabbitMQ as message brokers; compare configurations.
- [ ] P2-36 — Background task vs asynchronous request handler; durability and failure behavior (D2).

### 2.2 Error handling, testing & observability (D2 additions)

Practice: request an unknown product, test inventory operations and trace a request with logs.

- [ ] P2-37 — `Http404`, `get_object_or_404`, and custom 404/500 error handlers/templates.
- [ ] P2-38 — Django `TestCase`, test client and database isolation.
- [ ] P2-39 — Django `LOGGING` settings, loggers, handlers and formatters.
- [ ] P2-40 — Structured logging, request/response timing and request correlation; JSON formatter example (`python-json-logger`).

**Milestone:** Protected inventory pages, optimized report queries, tested CRUD, and demonstrated caching, logging and background-task concepts. Experimental alternatives need not all remain enabled.

---

## Phase 3 — Django REST Framework: Modern Web APIs

**Source:** D3 Module 02, pp. 5–6; D2 pp. 1–7.
**Outcome:** Add a REST API to the existing Django inventory project; reuse its ORM and models.

### 3.1 REST Foundations & Serialization

#### REST architecture

Practice: design `/api/products/` and `/api/products/<id>/` resources.

- [ ] P3-01 — DRF installation, `INSTALLED_APPS`, configuration and project folder structure.
- [ ] P3-02 — HTTP verbs: GET, POST, PUT, PATCH, DELETE and CRUD semantics.
- [ ] P3-03 — HTTP status codes: 200, 201, 204, 400, 401, 403, 404, 500 and appropriate usage.
- [ ] P3-04 — RESTful resource design principles.

#### Serializers

Practice: serialize products and reject negative prices, invalid quantities and inconsistent fields.

- [ ] P3-05 — `Serializer`.
- [ ] P3-06 — `ModelSerializer` and differences from `Serializer`.
- [ ] P3-07 — Field options: `required`, `allow_null`, `max_length`, `source` and related constraints.
- [ ] P3-08 — Read-only and write-only fields.
- [ ] P3-09 — Field-level validation: `validate_<field>()`.
- [ ] P3-10 — Object-level validation: `validate()`.
- [ ] P3-11 — `is_valid()`, `validated_data`, `save()` and error responses.

#### Nested serialization

Practice: return categories and suppliers with products and demonstrate controlled nested writes.

- [ ] P3-12 — Read-only nested serializers.
- [ ] P3-13 — Writable nested serializers.
- [ ] P3-14 — Override `create()` and `update()` for nested data.

### 3.2 Views, Routers & API Architecture

#### API views

Practice: implement the same product endpoint first as a function, then as a class.

- [ ] P3-15 — `@api_view` decorator and `Response`.
- [ ] P3-16 — `APIView` class and HTTP method handlers.
- [ ] P3-17 — Request parsing: `request.data`, `query_params`, headers, JSON/form/multipart input.
- [ ] P3-18 — Custom response structures.

#### Generic views and mixins

Practice: refactor product CRUD using reusable generic building blocks.

- [ ] P3-19 — `GenericAPIView`.
- [ ] P3-20 — `ListModelMixin`.
- [ ] P3-21 — `CreateModelMixin`.
- [ ] P3-22 — `RetrieveModelMixin`.
- [ ] P3-23 — `UpdateModelMixin`.
- [ ] P3-24 — `DestroyModelMixin`.

#### ViewSets and routers

Practice: simplify CRUD routes and expose a custom stock-adjustment action.

- [ ] P3-25 — `ViewSet`.
- [ ] P3-26 — `GenericViewSet`.
- [ ] P3-27 — `ModelViewSet`.
- [ ] P3-28 — `ReadOnlyModelViewSet`.
- [ ] P3-29 — `SimpleRouter`.
- [ ] P3-30 — `DefaultRouter`.
- [ ] P3-31 — Custom `@action` decorators.

### 3.3 Security, Filtering & Enterprise Features

#### Authentication

Practice: protect the inventory API and compare how clients authenticate.

- [ ] P3-32 — Basic Authentication (local learning example; HTTPS required for real use).
- [ ] P3-33 — Session Authentication.
- [ ] P3-34 — Token Authentication.
- [ ] P3-35 — JWT authentication with `djangorestframework-simplejwt`.

#### Permissions

Practice: allow authorized staff to read products and restrict modifications to permitted users.

- [ ] P3-36 — `AllowAny`.
- [ ] P3-37 — `IsAuthenticated`.
- [ ] P3-38 — `IsAdminUser`.
- [ ] P3-39 — Custom permission classes using `BasePermission`.

#### Filtering, searching and pagination

Practice: filter by category, search product names, order by price and paginate the inventory list.

- [ ] P3-40 — `django-filter` integration.
- [ ] P3-41 — `SearchFilter`.
- [ ] P3-42 — `OrderingFilter`.
- [ ] P3-43 — `PageNumberPagination`.
- [ ] P3-44 — `LimitOffsetPagination`.
- [ ] P3-45 — `CursorPagination`.

#### Throttling and API versioning

Practice: limit requests and demonstrate two versions of a product API in focused examples.

- [ ] P3-46 — Anonymous and user rate limits.
- [ ] P3-47 — Custom throttles.
- [ ] P3-48 — URL path versioning.
- [ ] P3-49 — Namespace versioning.
- [ ] P3-50 — Accept-header versioning.

#### Error handling, middleware, async and logging (D2)

Practice: produce a consistent API error for unavailable products and trace requests through Django's shared middleware.

- [ ] P3-51 — `APIException` and custom exception subclasses.
- [ ] P3-52 — Global `EXCEPTION_HANDLER` and consistent error responses.
- [ ] P3-53 — Shared Django middleware vs DRF-specific exception handling.
- [ ] P3-54 — DRF sync execution model, Celery for background work and async boundary comparison.
- [ ] P3-55 — Shared Django logging and structured API request/response logs.

#### Testing and documentation

Practice: test authenticated and unauthenticated CRUD requests; expose the OpenAPI schema.

- [ ] P3-56 — `APITestCase`.
- [ ] P3-57 — `APIClient` and authentication testing.
- [ ] P3-58 — Browsable API and OpenAPI schema generation with `drf-spectacular`.
- [ ] P3-59 — Swagger UI setup.

**Milestone:** A working authenticated product API with validation, search/filter/pagination, tested permissions and interactive documentation. Alternative authentication, pagination and routing styles can remain in Git history or focused examples.

---

## Phase 4 — FastAPI: High-Performance Async & Modern Python

**Source:** D3 Module 03, pp. 6–8; D2 pp. 1–7.
**Outcome:** Implement equivalent inventory endpoints in FastAPI, using its own persistence and API documentation for comparison.

### 4.1 Async Engine & Core Fundamentals

#### Async Python

Practice: simulate inventory report I/O and compare synchronous and concurrent execution.

- [ ] P4-01 — `asyncio` and the event loop.
- [ ] P4-02 — Non-blocking I/O.
- [ ] P4-03 — `async` and `await` keywords.
- [ ] P4-04 — ASGI protocol and its relationship to WSGI.
- [ ] P4-05 — Running apps with Uvicorn.

#### FastAPI foundations

Practice: return a minimal inventory response and inspect generated documentation.

- [ ] P4-06 — Application instantiation: `FastAPI()`.
- [ ] P4-07 — Path operation decorators (`@app.get`, `@app.post`, etc.).
- [ ] P4-08 — Automatic OpenAPI documentation: `/docs` and `/redoc`.
- [ ] P4-09 — Folder structure conventions and minimal setup (D2).

#### Type hints and Pydantic

Practice: define product create, update and response schemas and validate stock data.

- [ ] P4-10 — Pydantic `BaseModel`.
- [ ] P4-11 — Python type annotations.
- [ ] P4-12 — Automatic schema validation and validation errors.
- [ ] P4-13 — `Field` constraints (length, numeric bounds, patterns).
- [ ] P4-14 — Custom field validators and cross-field validation (D2).
- [ ] P4-15 — Nested schemas.
- [ ] P4-16 — Response model filtering with `response_model`.

### 4.2 Request Handling, Routing & Dependency Injection

#### Parameter extraction

Practice: find products by ID, filter by category and accept a validated product payload.

- [ ] P4-17 — Path parameters.
- [ ] P4-18 — Query parameters.
- [ ] P4-19 — Request headers.
- [ ] P4-20 — Cookies.
- [ ] P4-21 — Request bodies.
- [ ] P4-22 — Path and query validation using `Path` and `Query`.

#### Dependency injection

Practice: reuse inventory filtering, authorization and database-session dependencies.

- [ ] P4-23 — Reusable logic using `Depends`.
- [ ] P4-24 — Sub-dependencies.
- [ ] P4-25 — Class-based dependencies.
- [ ] P4-26 — Cleanup dependencies using `yield`.

#### APIRouter

Practice: separate product, category and authentication routes without unnecessary architecture.

- [ ] P4-27 — Modular applications with `APIRouter`.
- [ ] P4-28 — Route prefixes.
- [ ] P4-29 — Tags.
- [ ] P4-30 — Default responses.

### 4.3 Database Persistence & Async ORM

#### Database integration

Practice: configure async sessions and compare blocking and non-blocking database access.

- [ ] P4-31 — Synchronous vs asynchronous DB drivers.
- [ ] P4-32 — SQLAlchemy 2.0 Async integration; compare SQLModel as the syllabus alternative.
- [ ] P4-33 — Connection engine and async session handling.
- [ ] P4-34 — Dependency-injected database session (`get_db`) and cleanup.

#### CRUD mechanics

Practice: persist inventory records, then migrate a schema change.

- [ ] P4-35 — Async querying (`select`).
- [ ] P4-36 — Async insertion.
- [ ] P4-37 — Async update.
- [ ] P4-38 — Async deletion.
- [ ] P4-39 — Commit, refresh and rollback with async sessions.
- [ ] P4-40 — Database migrations using Alembic.

### 4.4 Security, Middleware & Advanced Async Features

#### Security and JWT

Practice: authenticate staff and restrict stock modifications. Review current library guidance before choosing actual hashing and token dependencies.

- [ ] P4-41 — Password hashing: Passlib and bcrypt as named in the guide; compare maintained alternatives if needed.
- [ ] P4-42 — OAuth2 password bearer flow (`OAuth2PasswordBearer`) in a local first-party learning example.
- [ ] P4-43 — JWT token generation and validation (signature, expiry, claims).
- [ ] P4-44 — Route protection through dependency injection.

#### Responses and exception handling

Practice: return JSON and a basic HTML response, stream an inventory report, download a file and handle missing products.

- [ ] P4-45 — `JSONResponse`.
- [ ] P4-46 — `HTMLResponse`.
- [ ] P4-47 — `StreamingResponse`.
- [ ] P4-48 — `FileResponse`.
- [ ] P4-49 — `HTTPException`.
- [ ] P4-50 — Custom global exception handlers.

#### Middleware and WebSockets

Practice: measure request duration, configure CORS in a controlled local example and send live stock updates to a minimal client.

- [ ] P4-51 — Built-in `CORSMiddleware`.
- [ ] P4-52 — Custom ASGI middleware and request/response lifecycle; compare `BaseHTTPMiddleware` (D2).
- [ ] P4-53 — Timing middleware.
- [ ] P4-54 — Real-time communication using WebSockets.
- [ ] P4-55 — Structured logging, request IDs, `structlog` and `contextvars` (D2).

#### Background tasks and multiprocessing

Practice: perform a small non-critical report/log action after returning a response; compare offloading blocking work and durable workers.

- [ ] P4-56 — Offload I/O operations with `BackgroundTasks`.
- [ ] P4-57 — Worker-thread execution using `run_in_threadpool` (guide example for CPU-bound execution; compare limitations for CPU-heavy Python work).
- [ ] P4-58 — CPU-bound vs I/O-bound workloads; thread vs process execution and durability trade-offs (D2/D3 clarification).

#### Testing and deployment

Practice: test the inventory API without a live server, then run it in a local container.

- [ ] P4-59 — Async testing using `pytest`.
- [ ] P4-60 — `httpx.AsyncClient` with ASGI transport.
- [ ] P4-61 — Docker containerization.
- [ ] P4-62 — Gunicorn with Uvicorn workers; understand the worker architecture and verify the currently supported worker package before implementation.

**Milestone:** An equivalent, tested inventory API with async persistence, authorization and documented endpoints. Demonstrate advanced features locally without building a complex frontend.

---

## Phase 5 — Deck 2 comparison & final syllabus audit

**Source:** D2 pp. 1–7, supported by D3 pp. 1–8.
**Outcome:** Explain the same inventory operation across Django, DRF and FastAPI, identify the trade-offs, and verify learning evidence. Compare code already written; do not rebuild the entire application again.

### 5.1 Framework fundamentals & architectural overview (D2 p. 1)

- [ ] P5-01 — Core philosophy: Django full-stack MVT, DRF toolkit on Django, FastAPI API-first design.
- [ ] P5-02 — Execution and server layer: WSGI/ASGI, development and deployment servers.
- [ ] P5-03 — Performance and concurrency: sync, async, blocking I/O and workload-dependent trade-offs.
- [ ] P5-04 — Data validation and schemas: Forms/ModelForms vs serializers vs Pydantic.
- [ ] P5-05 — API documentation: external schema tooling, browsable API and automatic OpenAPI docs.
- [ ] P5-06 — Database and persistence: Django ORM shared with DRF vs separately selected FastAPI ORM.

### 5.2 Folder structure comparison (D2 p. 2)

- [ ] P5-07 — Explain Django's project/app structure, DRF extensions, and FastAPI's convention-based routers/schemas/models/dependencies structure.

### 5.3 Side-by-side code comparison (D2 pp. 2–7)

Use Product as the common example. Record equivalent file paths, sample requests, behavior differences and at least one trade-off for each row.

- [ ] P5-08 — Minimal application setup: return a response from each framework.
- [ ] P5-09 — Routing and endpoints: detail route, URL converters, router-generated routes and typed decorators.
- [ ] P5-10 — Request parameters and payload parsing: query, path, headers and JSON/form inputs.
- [ ] P5-11 — Data validation and typing: single-field, cross-field and invalid-input behavior.
- [ ] P5-12 — Database CRUD: Django ORM, DRF serializer/ViewSet operations and FastAPI async ORM.
- [ ] P5-13 — Authentication and security: sessions, tokens/JWT and route/permission protection.
- [ ] P5-14 — Middleware: Django/DRF shared middleware vs FastAPI ASGI middleware.
- [ ] P5-15 — Error and exception handling: missing product and invalid stock operation.
- [ ] P5-16 — Async execution and background tasks: Django async views, Celery for Django/DRF and FastAPI BackgroundTasks; compare durability.
- [ ] P5-17 — Testing approaches: `TestCase`, `APITestCase`/`APIClient`, `pytest`/`AsyncClient`.
- [ ] P5-18 — Logging and observability: configuration, structured logs, request IDs and response timing.

### 5.4 Final verification

- [ ] P5-19 — Audit all fourteen Deck 3 submodules against the checklist and actual learning evidence.
- [ ] P5-20 — Audit Deck 2's architecture, folder structure and all eleven named comparison topics against evidence.
- [ ] P5-21 — Explain and demonstrate core product CRUD without copying code blindly.
- [ ] P5-22 — Run tests and verify reproducible setup instructions for each implementation.
- [ ] P5-23 — Verify Git history and learning log; record open questions and any incomplete alternatives honestly.

---

## Learning evidence log

Add a row at the end of every completed learning session. For longer observations, use `LEARNING_LOG.md`.

| Date | Checklist IDs | What I implemented / verified | File, test or commit | Remaining doubts |
| --- | --- | --- | --- | --- |
| YYYY-MM-DD | P0-01 | Example: verified interpreter | `<path or commit>` | — |

The row above is a template, not a completed session. A useful commit can cover multiple related IDs, and not every theory-only item needs its own commit.

Example Git workflow (review files before staging):

```bash
git status
git add deck_2_3/SYLLABUS.md
git diff --cached
git commit -m "docs: add combined deck 2 and 3 learning syllabus"
```

## Project guardrails

- Minimal UI: HTML forms, tables, simple CSS; APIs tested through browsable API, Swagger UI or an HTTP client.
- Introduce Product first; Category, Supplier, StockMovement and User/Profile only when needed for the lesson.
- Use dummy inventory records and local accounts. Do not commit secrets, tokens, `.env`, virtual environments or local databases containing sensitive data.
- Keep business rules consistent between implementations (e.g. nonnegative stock and price, unique SKU); use decimal-based money handling when persisting prices.
- Use focused experiments and Git history to preserve alternative implementations instead of running every technology at once.
- The syllabus retains source terminology, including older or alternative tooling. Verify installed versions and official documentation at implementation time; do not blindly copy deprecated examples.
- Do not mark a concept complete merely because a file exists or a command ran successfully.
