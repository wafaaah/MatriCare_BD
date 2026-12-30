# MatriCare BD

MatriCare BD is a Django prototype for maternal care coordination and education in Bangladesh. It provides role based areas for patients, doctors, community health workers, and administrators.

**Live demo:** [matricarebd.onrender.com](https://matricarebd.onrender.com)

This project is for demonstration and learning. It is not a diagnostic or treatment system. Pregnancy due dates calculated from the last menstrual period are estimates and should be reviewed by a qualified health professional.

## Features

- Role aware dashboards and navigation
- Patient profiles and emergency cards
- Pregnancy records and estimated due dates
- Appointment requests, doctor availability, and rescheduling workflows
- Facility listings and maternal health education
- Health records, medication records, and vaccination records
- Reminders, referrals, follow up tasks, and postnatal check ins
- English and Bangla language options
- Responsive layouts for desktop and mobile
- Django administration for staff users

## Technology

- Python 3.12 or later
- Django 5.2
- SQLite for local development
- PostgreSQL for hosted deployment
- Django templates, CSS, and JavaScript
- Tailwind CSS and daisyUI loaded from CDNs

## Run locally on Windows

Open PowerShell or Command Prompt in the folder containing `manage.py`.

### 1. Create and activate a virtual environment

PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Command Prompt:

```cmd
py -m venv .venv
.venv\Scripts\activate
```

### 2. Install dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 3. Set up the local database

```powershell
python manage.py migrate
```

### 4. Start Django

```powershell
python manage.py runserver
```

Open [http://127.0.0.1:8000/](http://127.0.0.1:8000/). Stop the server with `Ctrl+C`.

If environment activation does not work, use the virtual environment Python directly:

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

## User accounts

The public registration page creates patient accounts. Create doctor and community health worker accounts through Django admin, then set their account role. Staff status is needed for Django admin access.

Create a local administrator with:

```powershell
python manage.py createsuperuser
```

Then sign in at [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/).

## Synthetic demo data

The current expanded demo seed command is:

```powershell
python manage.py seed_demo_data
```

It creates fictional users and related maternal care records, including facilities, pregnancy records, availability, appointments, follow-ups, referrals, health records, medication and vaccination records, reminders, postnatal records, and education articles. The generated demo usernames are numbered from `01` to `15`:

| Role | Username | Password |
|---|---|---|
| Patient | `demo_patient_01` through `demo_patient_15` | `MatriCareDemo2026!` |
| Doctor | `demo_doctor_01` through `demo_doctor_15` | `MatriCareDemo2026!` |
| Community health worker | `demo_worker_01` through `demo_worker_15` | `MatriCareDemo2026!` |

The command is repeatable and uses `get_or_create` for its named demo data. Run it only in a database intended for synthetic demonstration data. These shared credentials are public demo credentials; do not use these accounts for real patient care or private information.

## Deploy on Render

1. Push the project to GitHub and connect the repository to a Render **Web Service**.
2. Create a Render PostgreSQL database. Copy its Internal Database URL.
3. Configure the web service with:

   **Build command**

   ```text
   pip install -r requirements.txt && python manage.py collectstatic --no-input && python manage.py migrate
   ```

   **Start command**

   ```text
   gunicorn config.wsgi:application --bind 0.0.0.0:$PORT
   ```

4. Set environment variables in the Render service:

   | Name | Value |
   |---|---|
   | `SECRET_KEY` | Generate a private value in Render |
   | `DEBUG` | `False` |
   | `DATABASE_URL` | Full Internal Database URL from Render PostgreSQL |

   The deployment settings should read Render's `RENDER_EXTERNAL_HOSTNAME` value for allowed hosts. Never commit the database URL or secret key.

5. Wait for the deployment to become Live, then open [https://matricarebd.onrender.com](https://matricarebd.onrender.com). Create an administrator in Render Shell if your plan provides Shell access:

   ```text
   python manage.py createsuperuser
   ```

6. The local SQLite database is separate from Render PostgreSQL. To load the synthetic dataset, make sure the seed command is included in the deployed repository and run `python manage.py seed_demo_data` against the Render database. Free Render services do not provide Shell; a one time seed can be run by temporarily adding that command to the build command, deploying once, and then removing it.

Render Free web services do not provide Shell access and may sleep when idle. Check Render's current plan limits before relying on a free service for persistent use.

## Main pages

| Page | Path |
|---|---|
| Home | `/` |
| Register | `/accounts/register/` |
| Login | `/accounts/login/` |
| Dashboard | `/dashboard/` |
| Appointments | `/appointments/` |
| Facilities | `/facilities/` |
| Reminders | `/reminders/` |
| Django admin | `/admin/` |

## Project folders

- `accounts/` — custom user model, login, and registration
- `appointments/` — appointments, availability, and rescheduling
- `core/` — home page, dashboard, reports, and management commands
- `education/` — educational articles
- `facilities/` — healthcare facilities
- `followups/` — follow up tasks and referrals
- `health_records/` — health, medication, and vaccination records
- `patients/` — patient profiles and emergency cards
- `pregnancies/` — pregnancy records and due date estimates
- `postnatal/` — postnatal records and check ins
- `reminders/` — patient reminders
- `templates/` — HTML templates
- `static/css/` and `static/js/` — styles and browser behavior

## Privacy

Use fictional data for demonstrations. Do not enter identifiable patient health information into this prototype or an unsecured deployment. Real use would require appropriate privacy, security, clinical, backup, and operational review.
