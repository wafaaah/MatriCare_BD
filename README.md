# MatriCare BD

A beginner-friendly Django maternal healthcare coordination and information-management academic project.

## Stack
- Python 3.11+
- Django 5.2
- SQLite (default); Django ORM can be configured for PostgreSQL later
- Django templates, HTML, CSS, JavaScript
- Tailwind CSS + daisyUI via CDN for development

## Important clinical and privacy boundaries
- This application supports care coordination, record keeping, reminders and education. It is not a diagnostic tool and does not prescribe treatment.
- LMP-based estimated due dates are estimates, not clinical confirmation.
- Use synthetic data for demos. Do not upload real patient information to an unsecured development server.
- Patient records are restricted by role and ownership in the starter implementation. A production deployment needs a security review, HTTPS, backups, secure file storage, audit review, and locally approved clinical workflows.
- The project does not claim to implement an official Bangladesh ANC schedule. Providers must follow current approved national guidance.

## Windows CMD setup
```cmd
py -m venv .venv
.venv\Scripts\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations accounts patients pregnancies facilities appointments health_records followups reminders postnatal education
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Open http://127.0.0.1:8000/

## First-time setup note
The custom user model is configured before initial migrations. Do not migrate the default Django user model first and then switch to `accounts.User`.

## Optional synthetic demo data
After migrations:
```cmd
python manage.py seed_demo
```
This creates example accounts with password `DemoPass123!`:
- `demo_patient`
- `demo_doctor`
- `demo_worker`

Change these credentials immediately if you reuse the environment. The command uses synthetic data only.

<<<<<<< HEAD
=======
### Faculty showcase walkthrough
1. Start the development server with `python manage.py runserver`.
2. Open the home page and use the **Open patient demo** card, or visit `/accounts/login/`.
3. Sign in as `demo_patient` with `DemoPass123!`.
4. Show the patient dashboard, pregnancy estimate, and confirmed appointment at Demo Community Clinic.
5. Visit **My pregnancies** or **Appointments** to show the linked records.

The showcase covers one small vertical slice of the larger project. Demo credentials are for a local classroom prototype only. Do not use real patient data or deploy with the demo accounts enabled.

>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
## Main routes
- `/` Home
- `/accounts/register/` Patient registration
- `/accounts/login/` Login
- `/dashboard/` Role-aware dashboard
- `/admin/` Django admin

## Frontend
The project uses the Tailwind browser CDN and daisyUI CDN for easy local setup. This is suitable for a classroom prototype, not production. A production build should compile Tailwind locally, pin dependencies, and remove browser-CDN usage.

## App modules
accounts, patients, pregnancies, facilities, appointments, health_records, followups, reminders, postnatal, education, core.

## Tests
```cmd
python manage.py test
```
<<<<<<< HEAD
=======
"# MatriCare_BD" 
>>>>>>> 3131f662f2ee1b4ca134303efc4a38e4a1096c32
