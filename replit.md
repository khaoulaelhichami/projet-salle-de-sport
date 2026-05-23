# GymVue — Full-Stack Gym Management System

A complete gym management application with Django REST Framework backend, Vue 3 frontend, and role-based dashboards for Admin, Coach, and Member.

## Run & Operate

- **Django Backend** workflow — runs `cd backend && python manage.py runserver 0.0.0.0:8000`
- **Vue Frontend** workflow — runs `cd frontend && npm run dev` on port 5173

One-time setup commands:
```bash
pip install -r backend/requirements.txt
cd backend && python manage.py migrate
cd frontend && npm install
```

Seed demo data:
```bash
cd backend && python seed_gym.py
```

## Demo Accounts

| Role   | Email                  | Password   |
|--------|------------------------|------------|
| Admin  | admin@gymvue.com       | admin123   |
| Coach  | coach@gymvue.com       | coach123   |
| Member | member@gymvue.com      | member123  |

## Stack

- **Backend**: Django 5.2, Django REST Framework, JWT (SimpleJWT), CORS
- **Frontend**: Vue 3 + Vite, Pinia, Vue Router, Axios
- **Database**: SQLite (dev) / MySQL (prod)
- **Auth**: JWT — access token (1h) + refresh token (7d)

## Where Things Live

```
backend/
  ecommerce/          Django project settings, urls, dashboard view
  apps/users/         Custom User model with role (admin/coach/member) + JWT auth
  apps/memberships/   Membership plans (monthly/quarterly/semi-annual/annual)
  apps/payments/      Payment records and stats
  apps/classes/       GymClass + ClassReservation
  apps/attendance/    Attendance check-in/check-out
  apps/equipments/    Equipment inventory + maintenance records
  apps/notifications/ User notifications

frontend/
  src/layouts/        AppLayout.vue (sidebar + topbar shell)
  src/components/     Sidebar.vue, TopBar.vue
  src/views/admin/    Dashboard, Members, Coaches, Classes, Memberships,
                      Payments, Attendance, Equipments, Notifications
  src/views/coach/    Dashboard, Classes, Attendance
  src/views/member/   Dashboard, Membership, Classes, Attendance, Payments, Notifications
  src/views/          Login, Register, Profile
  src/stores/         auth.js (Pinia)
  src/services/api.js Axios service layer for all API calls
  src/router/         Vue Router with role-based auth guards
```

## User Roles & Permissions

- **Admin**: Full access — manage all members, coaches, classes, memberships, payments, equipment, notifications
- **Coach**: View own classes, see class rosters, view attendance records
- **Member**: View own membership/payments, browse & reserve classes, check in/out, read notifications

## API Endpoints

| Method | Path | Description |
|--------|------|-------------|
| POST | /api/auth/register/ | Register (defaults to member role) |
| POST | /api/auth/login/ | Login, returns JWT tokens + user |
| POST | /api/auth/logout/ | Blacklist refresh token |
| GET/PATCH | /api/auth/profile/ | Get or update profile |
| GET | /api/auth/users/ | List all users (admin) |
| GET | /api/auth/members/ | List members only |
| GET | /api/auth/coaches/ | List coaches only |
| GET/POST | /api/memberships/ | List or create memberships |
| GET | /api/memberships/my/ | Current user's memberships |
| GET/POST | /api/payments/ | List or create payments |
| GET | /api/payments/stats/ | Revenue stats (admin) |
| GET/POST | /api/classes/ | List or create classes |
| GET | /api/classes/my-classes/ | Coach's own classes |
| GET/POST | /api/classes/reservations/ | List or create reservations |
| POST | /api/attendance/checkin/ | Check in |
| POST | /api/attendance/checkout/ | Check out |
| GET/POST | /api/equipments/ | List or create equipment |
| GET | /api/notifications/ | User's notifications |
| POST | /api/notifications/create/ | Send notification (admin) |
| POST | /api/notifications/{id}/read/ | Mark as read |
| GET | /api/dashboard/stats/ | Admin dashboard stats |

## MySQL Setup (Production)

Create a `.env` in `backend/` based on `.env.example`:
```
MYSQL_HOST=your-mysql-host
MYSQL_DATABASE=ecommerce_db
MYSQL_USER=root
MYSQL_PASSWORD=yourpassword
```

## User Preferences

_Populate as you build._
