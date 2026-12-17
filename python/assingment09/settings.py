
# ==========================================================
# Assignment 9: Notice Board Page in Django
# File: campus/settings.py
# ==========================================================

# INSTALLED_APPS contains all applications registered
# inside the Django project.
#
# Django must know about the notices application
# before creating its database tables.
#
# Replace only the existing INSTALLED_APPS list.
# Do not delete the remaining settings.py code.

INSTALLED_APPS = [

    # Default Django applications.

    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Our custom notice board application.

    "notices",

]
