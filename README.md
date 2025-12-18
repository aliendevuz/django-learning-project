# Django learning project

For education purpose

## Quick start

Follow these steps from a PowerShell prompt on Windows. Run commands from the repository root unless noted otherwise.

1. Clone the repository

```powershell
git clone https://github.com/aliendevuz/django-learning-project.git
cd django_learning_project
cd learning
```

2. Create and activate a virtual environment

```powershell
python -m venv venv
.\venv\Scripts\Activate
```

3. Install dependencies

If this project includes a `requirements.txt` file, run:

```powershell
pip install -r requirements.txt
```

If not, install Django (development):

```powershell
pip install django
```

4. Prepare the database and run the development server

```powershell
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

5. Common commands

- Create a superuser: `python manage.py createsuperuser`
- Run tests: `python manage.py test`

If you want to run on a different port or allow external access:

```powershell
python manage.py runserver 0.0.0.0:8000
```

Enjoy learning Django!
