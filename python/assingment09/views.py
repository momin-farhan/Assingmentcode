
# ==========================================================
# Assignment 9: Notice Board Page in Django
# File: notices/views.py
# ==========================================================

# AIM:
# To retrieve all notices from the database
# and display them using an HTML template.


# Import Django's render function.
#
# render() combines an HTML template with data
# and returns an HTTP response.

from django.shortcuts import render


# Import the Notice model from models.py.
#
# The dot represents the current application.

from .models import Notice


# Create a function-based view.
#
# request contains information about the
# incoming HTTP request from the browser.

def notice_list(request):

    # Retrieve all notices from the database.
    #
    # Notice.objects provides access to Django ORM.
    #
    # order_by() sorts the database records.
    #
    # The minus sign before posted_on indicates
    # descending order.
    #
    # Therefore, the newest notices appear first.

    notices = Notice.objects.order_by("-posted_on")


    # Render the HTML template.
    #
    # First argument:
    # request - Incoming HTTP request.
    #
    # Second argument:
    # Path of the HTML template.
    #
    # Third argument:
    # Context dictionary containing database records.
    #
    # The HTML template accesses the records
    # using the variable name notices.

    return render(
        request,
        "notices/notice_list.html",
        {"notices": notices}
    )


# ==========================================================
# END OF views.py
# ==========================================================
