# Todo App (Django)
## Setup

1. Create a database named `todo_db` in PostgreSQL (in pgAdmin4).

2. In `todo_project/settings.py`, set the `PASSWORD` in the `DATABASES` block to your PostgreSQL password. The project connects as the `postgres` user to `todo_db` on `localhost:5432`.

3. Create and activate a virtual environment:

       python -m venv venv
       venv\Scripts\activate

4. Install dependencies:

       pip install -r requirements.txt

5. Run the migrations:

       python manage.py migrate

6. Start the server:

       python manage.py runserver

7. Open http://127.0.0.1:8000/tasks/

