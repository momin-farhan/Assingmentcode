
# ==========================================================
# Assignment 9: Notice Board Page in Django
# File: notices/models.py
# ==========================================================

# AIM:
# To define the database structure for college notices.


# Import Django's built-in models module.
#
# This module provides classes for creating
# database tables and defining their fields.

from django.db import models


# Create a model named Notice.
#
# models.Model is Django's base model class.
#
# Inheriting from models.Model allows Django
# to create and manage the database table.

class Notice(models.Model):

    # Store the title of the notice.
    #
    # CharField stores short text values.
    # Maximum allowed length is 100 characters.

    title = models.CharField(max_length=100)


    # Store the notice category.
    #
    # Examples:
    # Exam
    # Library
    # Event
    #
    # Maximum allowed length is 20 characters.

    category = models.CharField(max_length=20)


    # Store the date on which the notice was posted.
    #
    # DateField stores a calendar date without time.

    posted_on = models.DateField()


    # __str__() returns a readable representation
    # of the Notice object.
    #
    # Instead of displaying Notice object (1),
    # Django displays the notice title.

    def __str__(self):

        return self.title


# ==========================================================
# END OF models.py
# ==========================================================
