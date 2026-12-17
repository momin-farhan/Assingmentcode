
# ==========================================================
# Assignment 9: Notice Board Page in Django
# File: notices/urls.py
# ==========================================================

# AIM:
# To connect the application URL with its view.


# Import Django's URL routing function.

from django.urls import path


# Import views.py from the current application.

from . import views


# urlpatterns contains all URL routes
# belonging to this application.

urlpatterns = [

    # Empty path represents the application's
    # base URL.
    #
    # views.notice_list is the function executed
    # when this URL is requested.
    #
    # name provides a reusable name for the route.

    path("", views.notice_list, name="notice_list"),

]


# ==========================================================
# END OF notices/urls.py
# ==========================================================
