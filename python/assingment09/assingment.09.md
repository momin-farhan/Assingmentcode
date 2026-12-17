# **Assignment 9: Notice Board Page in Django**

**Reference:** PDF pages 19–22.&#x20;

python assinment(1).pdf



This is your final Python assignment. In this assignment, we will develop a college notice board web application using Django, HTML and SQLite.

Unlike previous assignments, the output will appear in a web browser instead of the terminal.

## **1. Requirements**

| Requirement          | Details                                                                                 |
| -------------------- | --------------------------------------------------------------------------------------- |
| Programming language | Python 3.12 recommended                                                                 |
| Code editor          | Visual Studio Code                                                                      |
| VS Code extension    | Python by Microsoft                                                                     |
| Web framework        | Django 5                                                                                |
| External package     | `django`                                                                                |
| Frontend             | HTML, Django Template Language                                                          |
| Database             | SQLite                                                                                  |
| Project name         | `campus`                                                                                |
| Application name     | `notices`                                                                               |
| Model name           | `Notice`                                                                                |
| Server port          | 8000                                                                                    |
| Application URL      | [http://127.0.0.1:8000/notices/](http://127.0.0.1:8000/notices/?utm_source=chatgpt.com) |

No MongoDB or MySQL installation is required. Django uses SQLite by default.

## **2. Expected final output**

Your application should look like this after adding the three notices.

127.0.0.1:8000/notices/

Illustrative browser preview based on the HTML and sample records provided in your PDF.

## **3. Step 1: Install required software**

If you have completed the previous eight assignments, Python and VS Code should already be installed.

Open your VS Code terminal and verify Python:

```
python --version
```

Recommended output:

```
Python 3.12.x
```

If Python is not installed, download it from [python.org](https://www.python.org/downloads/?utm_source=chatgpt.com).

## **4. Step 2: Create the assignment folder**

Open your `Python_Assignments` folder in VS Code.

Execute:

```
mkdir Assignment_09
cd Assignment_09
```

All remaining terminal commands should be executed inside this folder.

## **5. Step 3: Create a virtual environment**

A virtual environment keeps the Django project's dependencies separate from other Python projects.

Execute:

```
python -m venv venv
```

Activate the virtual environment in PowerShell:

```
.\venv\Scripts\Activate.ps1
```

Your terminal should look similar to this:

```
(venv) PS D:\Python_Assignments\Assignment_09>
```

If PowerShell blocks activation, execute:

```
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Then activate the environment again.

## **6. Step 4: Install Django 5**

Execute:

```
python -m pip install "Django>=5.2,<5.3"
```

Verify the installation:

```
python -m django --version
```

Expected output:

```
5.2.x
```

The PDF requires Django 5. I selected the Django 5.2 release series for this implementation.

## **7. Step 5: Create the Django project**

Execute:

```
django-admin startproject campus .
```

The dot at the end creates the project inside your current folder instead of creating an additional outer folder.

Now create the Django application:

```
python manage.py startapp notices
```

Your folder structure should look like this:

```
Assignment_09/
├── venv/
├── campus/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── notices/
│   ├── migrations/
│   │   └── __init__.py
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── tests.py
│   └── views.py
└── manage.py
```

Django automatically generates these files. You do not need to create them manually.

## **8. Step 6: Register the application**

### **File 1:&#x20;**`campus/settings.py`

Open `settings.py` and locate `INSTALLED_APPS`.

Add `"notices"` to the existing list.

```
# ==========================================================# Assignment 9: Notice Board Page in Django# File: campus/settings.py# ==========================================================# INSTALLED_APPS contains all applications registered# inside the Django project.## Django must know about the notices application# before creating its database tables.## Replace only the existing INSTALLED_APPS list.# Do not delete the remaining settings.py code.INSTALLED_APPS = [    # Default Django applications.    "django.contrib.admin",    "django.contrib.auth",    "django.contrib.contenttypes",    "django.contrib.sessions",    "django.contrib.messages",    "django.contrib.staticfiles",    # Our custom notice board application.    "notices",]
```

Save the file using Ctrl + S.

## **9. Step 7: Create the database model**

### **File 2:&#x20;**`notices/models.py`

A model defines the structure of data stored in the database.

Our notice model contains three custom fields.

| Field       | Data type               | Constraint             |
| ----------- | ----------------------- | ---------------------- |
| `title`     | CharField               | Maximum 100 characters |
| `category`  | CharField               | Maximum 20 characters  |
| `posted_on` | DateField               | Stores a date          |
| `id`        | Automatically generated | Primary key            |

Replace the existing code in `notices/models.py` with:

```
# ==========================================================# Assignment 9: Notice Board Page in Django# File: notices/models.py# ==========================================================# AIM:# To define the database structure for college notices.# Import Django's built-in models module.## This module provides classes for creating# database tables and defining their fields.from django.db import models# Create a model named Notice.## models.Model is Django's base model class.## Inheriting from models.Model allows Django# to create and manage the database table.class Notice(models.Model):    # Store the title of the notice.    #    # CharField stores short text values.    # Maximum allowed length is 100 characters.    title = models.CharField(max_length=100)    # Store the notice category.
```

## **10. Step 8: Create the view**

### **File 3:&#x20;**`notices/views.py`

A view receives an HTTP request, retrieves the required data and returns a response.

Replace the existing code with:

```
# ==========================================================# Assignment 9: Notice Board Page in Django# File: notices/views.py# ==========================================================# AIM:# To retrieve all notices from the database# and display them using an HTML template.# Import Django's render function.## render() combines an HTML template with data# and returns an HTTP response.from django.shortcuts import render# Import the Notice model from models.py.## The dot represents the current application.from .models import Notice# Create a function-based view.## request contains information about the# incoming HTTP request from the browser.def notice_list(request):    # Retrieve all notices from the database.    #    # Notice.objects provides access to Django ORM.
```

## **11. Step 9: Configure application URLs**

### **File 4:&#x20;**`notices/urls.py`

Django does not automatically generate this file when creating an application.

Create a new file named `urls.py` inside the `notices` folder.

```
# ==========================================================# Assignment 9: Notice Board Page in Django# File: notices/urls.py# ==========================================================# AIM:# To connect the application URL with its view.# Import Django's URL routing function.from django.urls import path# Import views.py from the current application.from . import views# urlpatterns contains all URL routes# belonging to this application.urlpatterns = [    # Empty path represents the application's    # base URL.    #    # views.notice_list is the function executed    # when this URL is requested.    #    # name provides a reusable name for the route.    path("", views.notice_list, name="notice_list"),]
```

## **12. Step 10: Configure project URLs**

### **File 5:&#x20;**`campus/urls.py`

This file connects the main Django project with the notices application.

Replace the existing code with:

```
# ==========================================================# Assignment 9: Notice Board Page in Django# File: campus/urls.py# ==========================================================# AIM:# To configure the main URL routes of the Django project.# Import Django's built-in admin application.from django.contrib import admin# path:# Defines a URL route.## include:# Connects URL routes from another application.from django.urls import include, path# Define the main project URL patterns.urlpatterns = [    # Default Django administration route.    #    # URL:    # http://127.0.0.1:8000/admin/    path("admin/", admin.site.urls),
```

## **13. Step 11: Create the HTML template**

### **File 6:&#x20;**`notices/templates/notices/notice_list.html`

Inside the `notices` application, manually create the following folders and file:

```
notices/
└── templates/
    └── notices/
        └── notice_list.html
```

Make sure you create both folders. The second `notices` folder prevents template naming conflicts between Django applications.

Copy the following code into `notice_list.html`.

```

<!-- ======================================================
     Assignment 9: Notice Board Page in Django
     File: notices/templates/notices/notice_list.html
     ====================================================== -->

<!-- AIM:
     To display college notices using HTML
     and Django Template Language.
-->

<!DOCTYPE html>

<html>

<head>

    <!-- Title displayed in the browser tab. -->

    <title>Notice Board</title>

</head>

<body>

    <!-- Main heading of the notice board. -->

    <h1>AMI Pune Notice Board</h1>


    <!-- Create a table with visible borders
         and spacing inside the cells. -->

    <table border="1" cellpadding="6">

        <!-- Table header row. -->

        <tr>

            <th>Date</th>

            <th>Category</th>

            <th>Title</th>

        </tr>


        <!-- Django template for loop.
             The notices variable comes from views.py.

             Each individual notice is represented
             by the variable n.
        -->

        {% for n in notices %}

        <tr>

            <!-- Display the posted date.
                 The date filter converts the date
                 into DD-MM-YYYY format.
            -->

            <td>{{ n.posted_on|date:"d-m-Y" }}</td>


            <!-- Display the notice category. -->

            <td>{{ n.category }}</td>


            <!-- Display the notice title. -->

            <td>{{ n.title }}</td>

        </tr>


        <!-- The empty block executes when
             there are no notices in the database.
        -->

        {% empty %}

        <tr>

            <!-- colspan="3" combines all three columns
                 into a single table cell.
            -->

            <td colspan="3">No notices yet.</td>

        </tr>


        <!-- End of the Django template loop. -->

        {% endfor %}

    </table>


    <!-- The length filter returns the total
         number of notices.
    -->

    <p>Total notices: {{ notices|length }}</p>

</body>

</html>

<!-- ======================================================
     END OF notice_list.html
     ====================================================== -->

```

## **14. Step 12: Create database migrations**

We have defined the model, but the database table does not exist yet.

Open the VS Code terminal. Make sure you are in the folder containing `manage.py`.

Execute:

```
python manage.py makemigrations notices
```

Expected output:

```
Migrations for 'notices':
  notices\migrations\0001_initial.py
    + Create model Notice
```

Now apply the migrations:

```
python manage.py migrate
```

Expected output will include:

```
Operations to perform:
  Apply all migrations: admin, auth, contenttypes,
  notices, sessions

Running migrations:
  ...
  Applying notices.0001_initial... OK
  ...
```

Django automatically creates the SQLite database file:

```
db.sqlite3
```

| Command          | Responsibility                             |
| ---------------- | ------------------------------------------ |
| `makemigrations` | Generate instructions for database changes |
| `migrate`        | Apply those instructions to the database   |

## **15. Step 13: Run the Django development server**

Execute:

```
python manage.py runserver
```

Expected terminal output:

```
Watching for file changes with StatReloader
Performing system checks...

System check identified no issues (0 silenced).

Starting development server at
http://127.0.0.1:8000/

Quit the server with CTRL-BREAK.
```

Open your browser and visit:

[http://127.0.0.1:8000/notices/](http://127.0.0.1:8000/notices/?utm_source=chatgpt.com)

### **Expected output before adding notices**

127.0.0.1:8000/notices/

This confirms that your URL routing, view, model and HTML template are connected correctly.

## **16. Step 14: Insert notices using Django shell**

The PDF requires three notices to be inserted into the database.&#x20;

python assinment(1).pdf



| Title                             | Category | Posted date |
| --------------------------------- | -------- | ----------- |
| Internal exam timetable published | Exam     | 10-11-2025  |
| Library closed on Saturday        | Library  | 14-11-2025  |
| Python workshop registration open | Event    | 03-11-2025  |

Keep the Django server running.

Open a second terminal in VS Code by clicking the `+` icon in the terminal panel.

Activate the virtual environment if required:

```
.\venv\Scripts\Activate.ps1
```

Start the Django shell:

```
python manage.py shell
```

You will see a Python interactive prompt:

```
>>>
```

Now execute the following Python code inside the Django shell.

```
    posted_on=date(2025, 11, 10))# ----------------------------------------------------------# Insert Notice 2# ----------------------------------------------------------Notice.objects.create(    title="Library closed on Saturday",    category="Library",    posted_on=date(2025, 11, 14))# ----------------------------------------------------------# Insert Notice 3# ----------------------------------------------------------Notice.objects.create(    title="Python workshop registration open",    category="Event",    posted_on=date(2025, 11, 3))# ----------------------------------------------------------# Verify the number of records# ----------------------------------------------------------# count() returns the number of database records.print(Notice.objects.count())# Expected output:# 3# Exit the Django shell.exit()
```

Refresh your browser using Ctrl + R.

## **17. Final expected output**

127.0.0.1:8000/notices/

Notice that the library notice appears first, even though we inserted the exam notice first.

This happens because of:

```
Notice.objects.order_by("-posted_on")
```

Django sorts the notices from the newest date to the oldest date.

## **18. Final project folder structure**

After completing all steps, your project should look like this:

```
Assignment_09/
│
├── venv/
│
├── campus/
│   ├── __init__.py
│   ├── asgi.py
│   ├── settings.py                 # Modified
│   ├── urls.py                     # Modified
│   └── wsgi.py
│
├── notices/
│   ├── migrations/
│   │   ├── __init__.py
│   │   └── 0001_initial.py         # Auto-generated
│   │
│   ├── templates/
│   │   └── notices/
│   │       └── notice_list.html    # Created manually
│   │
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py                   # Modified
│   ├── tests.py
│   ├── urls.py                     # Created manually
│   └── views.py                    # Modified
│
├── db.sqlite3                      # Auto-generated
└── manage.py
```

## **19. Understanding Django MVT architecture**

Django follows the Model-View-Template architecture.

| Component  | Responsibility                     | File               |
| ---------- | ---------------------------------- | ------------------ |
| Model      | Manage database structure and data | `models.py`        |
| View       | Process requests and retrieve data | `views.py`         |
| Template   | Display data using HTML            | `notice_list.html` |
| URL router | Connect URLs with views            | `urls.py`          |
| Settings   | Configure the project              | `settings.py`      |

## **20. Interactive notice board simulation**

This simulation demonstrates how adding database records changes the notice board output.

### **AMI Pune Notice Board**

0 notices

Database sorting

Newest firstOldest first

| Date            | Category | Title |
| --------------- | -------- | ----- |
| No notices yet. |          |       |

Total notices: 0

Current ORM query

Notice.objects.order_by("-posted_on")

Next record: Internal exam timetable published

&#x20;Insert notice 1 Reset

This is an educational simulation, not a running Django server.

## **21. All terminal commands in sequence**

Keep this section for your practical examination.

```

# Create assignment folder.

mkdir Assignment_09
cd Assignment_09

# Create virtual environment.

python -m venv venv

# Activate virtual environment.

.\venv\Scripts\Activate.ps1

# Install Django 5.

python -m pip install "Django>=5.2,<5.3"

# Verify Django installation.

python -m django --version

# Create Django project.

django-admin startproject campus .

# Create Django application.

python manage.py startapp notices

# IMPORTANT:
# Complete all six file changes explained above
# before executing the migration commands.

# Generate database migrations.

python manage.py makemigrations notices

# Apply database migrations.

python manage.py migrate

# Start Django development server.

python manage.py runserver

# Open another terminal and activate venv.

# Start Django shell to insert notices.

python manage.py shell

# Execute the three Notice.objects.create()
# statements inside the Django shell.

# Exit the shell and refresh the browser.

```

## **22. Concepts covered**

| Concept             | Purpose                                  |
| ------------------- | ---------------------------------------- |
| Django              | Python web development framework         |
| Virtual environment | Isolate project dependencies             |
| Django project      | Main application configuration           |
| Django app          | Independent functional module            |
| MVT architecture    | Separate data, logic and presentation    |
| Model               | Define database structure                |
| ORM                 | Perform database operations using Python |
| `CharField`         | Store short text                         |
| `DateField`         | Store dates                              |
| View                | Handle HTTP requests                     |
| `render()`          | Generate an HTML response                |
| Context dictionary  | Pass data from view to template          |
| URL routing         | Connect URLs to views                    |
| `include()`         | Include application routes               |
| Migration           | Manage database schema changes           |
| SQLite              | Lightweight relational database          |
| QuerySet            | Collection of database query results     |
| `order_by()`        | Sort database records                    |
| Template tags       | Execute template logic                   |
| Template filters    | Format template values                   |
| Django shell        | Interact with models using Python        |

## **23. Common errors and solutions**

| Error                             | Solution                                              |
| --------------------------------- | ----------------------------------------------------- |
| `No module named django`          | Activate venv and install Django.                     |
| `django-admin is not recognized`  | Use `python -m django startproject campus .`          |
| `TemplateDoesNotExist`            | Verify `notices/templates/notices/notice_list.html`.  |
| `no such table: notices_notice`   | Execute `makemigrations` and `migrate`.               |
| `ModuleNotFoundError: notices`    | Verify application folder and `INSTALLED_APPS`.       |
| Page not found (404)              | Check both `urls.py` files and the browser URL.       |
| Port 8000 already in use          | Execute `python manage.py runserver 8001`.            |
| PowerShell execution policy error | Use the process-level execution policy command above. |
| Total notices shows 0             | Insert the records using Django shell.                |
| Total notices shows 6             | The sample insertion commands were executed twice.    |
| `IndentationError`                | Use consistent four-space indentation.                |
| `manage.py` not found             | Open the terminal in the project root folder.         |

