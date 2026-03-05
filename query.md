1.why we make virtual env to create an application in django
We use virtual environments in Django to isolate project dependencies, avoid version conflicts, and ensure consistent development and deployment across environments
2. What is pip?
pip is the default package manager for Python like NPM in javascript.
3. What is uv?
uv is a modern, ultra-fast Python package and environment manager developed by Astral (makers of Ruff).
Replaces pip + virtualenv + pip-tools
Creates virtual environments
Installs dependencies 10–100x faster than pip
4.Why we use UV while PIP is available?
pip is the standard Python package installer, while uv is a modern, high-performance tool that manages virtual environments and dependencies much faster than pip.
5.what is jinja in django and DTL.
In Django, Jinja (Jinja2) is an alternative template engine used to render HTML pages.
By default, Django uses the Django Template Language (DTL), but Django also supports Jinja2.
Jinja is a fast, flexible template engine supported by Django as an alternative to the default Django Template Language, commonly used for advanced or Flask-style templating.
jinja2-
Insert dynamic data into HTML
Use loops, conditions, filters
Separate UI (HTML) from business logic (Python)
basic syntax of jija2
----------------------------------------
<h1>Hello {{ user.name }}</h1>

{% if user.is_admin %}
  <p>Admin Panel</p>
{% endif %}
-------------------------------------
6.JINJA2 v/s DTL syntax
DTL is Django’s secure, restricted default template engine, while Jinja is a faster, more flexible alternative that allows Python-like expressions and function calls.
same syntex-Basic Variable Rendering,If Condition,For Loop,Filters,Template Inheritance
different syntex-Calling Functions / Methods,Setting Variables Inside Template
7.As note after creating each app into django project we need to tell the project that a new app is added through setting (Installed_app)
8.Some basic command-
to actiave virtual env-.venv\Scripts\activate

9.how Django render the template html file.
Django searches templates in order, using the paths defined in settings.py, and renders the first matching template it finds.
Django does not prioritize an app’s templates based on where the view is located; it always searches project-level templates first and then app-level templates in INSTALLED_APPS order.