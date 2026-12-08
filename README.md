# Auto Finder

Auto Finder is a simple used-car marketplace demo. Visitors can browse and filter vehicle listings, open a contact form for a listing, and save inquiries. The data is stored in SQLite through Django models.

## Run in VS Code

In the project folder terminal, run:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000. Create an admin login with `python manage.py createsuperuser`, then open http://127.0.0.1:8000/admin/ to manage car listings and inquiries.

Eight fictional sample cars are loaded in the current local database. Add new listings in the admin. `db.sqlite3` is local data and excluded from Git.

## Main files

- `cars/models.py`: Car and Inquiry database tables.
- `cars/views.py`: Search, filtering, and inquiry processing.
- `cars/templates/`: Basic pages shown to the user.
- `cars/admin.py`: Admin interface for managing records.

The original `app.py` and `schema.sql` are kept as the earlier SQLite version. Start this Django version with `python manage.py runserver`.
