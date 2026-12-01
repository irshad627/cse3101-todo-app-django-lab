# Todo App (Django + PostgreSQL)

See the setup steps in the chat reply. Quick version:

    python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    # create DB + user in psql (see below), then:
    python manage.py migrate
    python manage.py runserver

Open http://127.0.0.1:8000/tasks/

PostgreSQL setup (psql as the postgres superuser):

    CREATE DATABASE todo_db;
    CREATE USER todo_user WITH PASSWORD 'todo_password';
    GRANT ALL PRIVILEGES ON DATABASE todo_db TO todo_user;
    \c todo_db
    GRANT ALL ON SCHEMA public TO todo_user;
    ALTER DATABASE todo_db OWNER TO todo_user;
