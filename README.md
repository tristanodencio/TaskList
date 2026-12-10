# TaskList

TaskList is a Vue frontend backed by a Django REST API and PostgreSQL.

## Before you start

- Git
- Python and the Python launcher (`py`)
- Node.js 22.18+ or 24.12+
- A running PostgreSQL server. DBeaver is only a database client; it does not install or run PostgreSQL.

## 1. Clone the repository

Install Git if needed, then open PowerShell and run the following. Replace the URL with the clone URL from the repository's GitHub (or other Git hosting) page:

```powershell
git clone <repository-url>
cd TaskList
```

If Git cloned the project into a folder with a different name, `cd` into that folder instead. Run the remaining commands from the repository root.

## 2. Setup on Windows

### Create the local database

Start PostgreSQL, then create the database named in `Backend\.env` (the example uses `tasklist_db`). You can do this in DBeaver by connecting to your local PostgreSQL server and creating a database, or from `psql`:

```sql
CREATE DATABASE tasklist_db;
```

If the database already exists, do not create it again.

### Configure and install the backend

Open PowerShell at the cloned repository root and run:

```powershell
py -m venv Backend\.venv
.\Backend\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item Backend\.env.example Backend\.env
```

Edit `Backend\.env` and set `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST`, and `DB_PORT` to match your local PostgreSQL server. `DB_PASSWORD` must be your PostgreSQL user's password. Keep `Backend\.env` private; it is local configuration and should not be committed.

### Start the Django API

In the same PowerShell window:

```powershell
Set-Location Backend
python manage.py migrate
python manage.py seed
python manage.py runserver
```

`migrate` creates the tables. `seed` is optional and adds sample users and tasks. Leave this terminal running.

### Start the Vue frontend

Open a second PowerShell window at the repository root:

```powershell
Set-Location Frontend
npm ci
npm run dev
```

Open <http://localhost:5173>. The API is at <http://127.0.0.1:8000/api/>. Django validates task data; send `POST /api/tasks/<id>/toggle/` to toggle a task's completion state.

## Connect with DBeaver

Create a **PostgreSQL** connection using the same host, port, database name, username, and password in `Backend\.env`. After connecting, expand the database's `public` schema and refresh its tables. Django's migrations create the tables; DBeaver does not create them automatically.

## Troubleshooting

- **Connection refused:** Make sure the PostgreSQL server is installed and running, and that `DB_HOST` and `DB_PORT` are correct.
- **Password authentication failed:** Check `DB_USER` and `DB_PASSWORD` in `Backend\.env`.
- **Database does not exist:** Create the database named by `DB_NAME`, then rerun `python manage.py migrate` from `Backend`.
- **Frontend says it cannot reach Django:** Keep the backend terminal running at port 8000, then refresh the page.

The API runs at <http://127.0.0.1:8000/api/>. To view the same database in DBeaver, create a PostgreSQL connection using the values in `Backend\.env`.

## Upload changes to GitHub

After editing files, open PowerShell at the repository root and review what changed:

```powershell
git status
```

Stage only the project files you intend to upload. For the setup-guide and configuration changes in this repository:

```powershell
git add README.md Backend/.env.example Backend/config/settings.py
git diff --cached --check
git diff --cached
```

Review the staged diff and make sure no `.env` file, password, or other private value is included. Then commit and push the current `main` branch:

```powershell
git commit -m "Add setup guide and database configuration"
git push origin main
```

GitHub may ask you to sign in or authorize Git Credential Manager. Do not use `git push --force` to resolve a rejected push; check the Git error first.
