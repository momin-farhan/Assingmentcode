
# ==========================================================
# Assignment 9: Notice Board Page in Django
# File: campus/urls.py
# ==========================================================

# AIM:
# To configure the main URL routes of the Django project.


# Import Django's built-in admin application.

from django.contrib import admin


# path:
# Defines a URL route.
#
# include:
# Connects URL routes from another application.

from django.urls import include, path


# Define the main project URL patterns.

urlpatterns = [

    # Default Django administration route.
    #
    # URL:
    # http://127.0.0.1:8000/admin/

    path("admin/", admin.site.urls),


    # Connect the notices application's URL routes.
    #
    # When the browser requests /notices/,
    # Django forwards the remaining URL path
    # to notices/urls.py.
    #
    # URL:
    # http://127.0.0.1:8000/notices/

    path("notices/", include("notices.urls")),

]


# ==========================================================
# END OF campus/urls.py
# ==========================================================
