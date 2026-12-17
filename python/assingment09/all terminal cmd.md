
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
