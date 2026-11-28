# Local Development Setup

This guide explains how to run the MyPortfolio Django backend on your machine. 
The backend serves both the website and the REST API used by the mobile app.

*Prerequisite: Linux shell, Python 3.10 or newer*

## 1. Initial Setup

From the project root:

```bash

# Create the virtual environment (skip if the env/ folder already exists)
python3 -m venv env

# Activate the virtual environment
source env/bin/activate

# Install dependencies
pip install -r requirements.txt

# Apply the migrations to create a local SQLite database (db.sqlite3)
python manage.py migrate

# Load the sample data and test accounts
# WARNING: This deletes all data and replaces it with samples.
python manage.py shell < import.py 

```

## 2. Run the server

```bash

# Activate the virtual environment, if it is not active yet
source env/bin/activate

# Start the server at http://localhost:8000
python manage.py runserver

# Press Ctrl+C to stop it.

```

## Additional Info

## Seeded accounts

| Username    | Role                                              |
| ----------- | ------------------------------------------------- |
| `superuser` | Owner: full access, including the admin panel     |
| `editor`    | Editor group: can edit achievements               |
| `user1`     | Regular user: can view and star items             |
| `user2`     | Regular user: can view and star items             |

Passwords are defined in [`seed/users.py`](seed/users.py).


### Running the Server

To confirm the server is running, open these addresses in a browser:

| URL                                     | What it shows                 |
| --------------------------------------- | ----------------------------- |
| http://localhost:8000/                  | Portfolio website             |
| http://localhost:8000/api/v1/projects/  | Project list as JSON          |
| http://localhost:8000/admin/            | Django admin panel            |

### API endpoints

- All paths below start with `/api/v1/`. For example, `projects/` means `http://localhost:8000/api/v1/projects/`
- `<id>` stands for the item's ID
- To act as a logged-in user, get a token from the login endpoint and send it with each request in the header `Authorization: Token <token>`. 
- The website uses its own session login instead.

### Accounts

| Action                              | Request                  | Who can use it |
| ----------------------------------- | ------------------------ | -------------- |
| Create an account and get a token   | `POST auth/register/`    | Anyone         |
| Log in and get a token              | `POST auth/token/`       | Anyone         |
| Log out and invalidate the token    | `POST auth/logout/`      | Logged in      |

### Projects

| Action                              | Request                       | Who can use it |
| ----------------------------------- | ----------------------------- | -------------- |
| List all projects                   | `GET projects/`               | Anyone         |
| Search projects by title            | `GET projects/?title=<text>`  | Anyone         |
| View one project                    | `GET projects/<id>/`          | Anyone         |
| Add a project                       | `POST projects/`              | Owner          |
| Replace a project                   | `PUT projects/<id>/`          | Owner          |
| Update some fields of a project     | `PATCH projects/<id>/`        | Owner          |
| Delete a project                    | `DELETE projects/<id>/`       | Owner          |
| Star or unstar a project            | `POST projects/<id>/star/`    | Logged in      |

### Achievements

| Action                              | Request                           | Who can use it  |
| ----------------------------------- | --------------------------------- | --------------- |
| List all achievements               | `GET achievements/`               | Anyone          |
| Search achievements by event name   | `GET achievements/?title=<text>`  | Anyone          |
| View one achievement                | `GET achievements/<id>/`          | Anyone          |
| Add an achievement                  | `POST achievements/`              | Owner           |
| Replace an achievement              | `PUT achievements/<id>/`          | Owner or editor |
| Update some fields of an achievement| `PATCH achievements/<id>/`        | Owner or editor |
| Delete an achievement               | `DELETE achievements/<id>/`       | Owner           |
| Star or unstar an achievement       | `POST achievements/<id>/star/`    | Logged in       |

## Running the tests

```bash
python manage.py test main
```
## PWS Deployment

```bash
git push pws main:master
```

Then, open the terminal and populate the database:

```bash
python manage.py shell < import.py 
```
