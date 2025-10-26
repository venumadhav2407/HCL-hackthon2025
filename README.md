# 🏦 SmartBank – Account Creation REST API

A secure, modular REST API for account creation and management, built with **Django** and **Django REST Framework (DRF)**.  
The API provides robust authentication, input validation, and role-based access control, following clean and scalable design principles.

---

## 🚀 Overview

**SmartBank API** allows users to securely create and manage their bank accounts.  
The system handles:
- **Account type selection**
- **Automatic account number generation**
- **Initial deposit validation**

It also implements modern security features like **JWT authentication**, **bcrypt password hashing**, **rate limiting**, and **RBAC (Role-Based Access Control)**.

---

## 🧱 Tech Stack

| Layer | Technology |
|-------|-------------|
| **Backend** | Python, Django REST Framework |
| **Authentication** | JWT (`djangorestframework-simplejwt`) |
| **Password Hashing** | bcrypt |****
| **Rate Limiting** | `django-ratelimit` |
| **Database** | PostgreSQL / SQLite (for dev) |
| **Frontend (Optional)** | React.js |
<!-- | **Containerization (Optional)** | Docker + Gunicorn + Nginx | -->


---

## 🧩 Modular Architecture
```
smartbank/
│
├── core/
│ ├── settings.py # Base + environment-specific settings
│ ├── urls.py # Root URL configuration
│ ├── utils/ # Common helpers (e.g., account number generator)
│
├── authentication/
│ ├── models.py # Custom user model (with roles)
│ ├── serializers.py # Login, registration serializers
│ ├── views.py # JWT login/register endpoints
│ ├── urls.py # Auth routes
│ └── permissions.py # Custom role permissions
│
├── accounts/
│ ├── models.py # Account model (type, balance, account_no)
│ ├── serializers.py # Account validation logic
│ ├── views.py # Account creation, retrieval, deposit APIs
│ ├── urls.py # Account routes
│ ├── services/ # Business logic (e.g., deposit validation)
│ └── tests/ # Unit tests
│
├── frontend/ (optional)
│ └── react/ # React-based UI (for admin dashboard)
│
└── requirements.txt

```

## 🧠 Core Flow

1. User **registers or logs in** using JWT.  
2. User **chooses an account type** (e.g., Savings, Current).  
3. System **auto-generates a unique account number**.  
4. API **validates initial deposit** against the minimum threshold.  
5. Account is **created and stored** securely in the database.

---

## 🔐 Role-Based Access Control

| Role | Permissions |
|------|--------------|
| **Admin** | Full access to all accounts and users |
| **Staff** | Can manage and view customer accounts |
| **Customer** | Can view and manage own account only |

---


## 🧩 API Endpoints
🔐 Authentication

| Method | Endpoint              | Description              |
| ------ | --------------------- | ------------------------ |
| `POST` | `/api/auth/register/` | Register new user        |
| `POST` | `/api/auth/login/`    | Obtain JWT tokens        |
| `POST` | `/api/auth/refresh/`  | Refresh access token     |
| `GET`  | `/api/auth/profile/`  | Get current user profile |


## 🏦 Account Management

| Method  | Endpoint                       | Description                      |
| ------- | ------------------------------ | -------------------------------- |
| `POST`  | `/api/accounts/create/`        | Create new bank account          |
| `GET`   | `/api/accounts/`               | List all accounts *(Admin only)* |
| `GET`   | `/api/accounts/<id>/`          | Retrieve single account details  |
| `PATCH` | `/api/accounts/<id>/deposit/`  | Deposit money                    |
| `PATCH` | `/api/accounts/<id>/withdraw/` | Withdraw money                   |


## DRF Permission Logic Flow

```

                +----------------------+
                |  User sends request  |
                +----------+-----------+
                           |
                           v
                 +-------------------+
                 | IsAuthenticated? |  <-- First check
                 +---------+---------+
                           |
           Yes -------------------- No
            |                        |
            v                        v
   +------------------+      Return 401 Unauthorized
   | Check endpoint    |
   | permissions      |
   +------------------+
            |
            v
  +----------------------------+
  | Endpoint type?             |
  | - Admin-only               |
  | - Staff-accessible         |
  | - Object-specific          |
  +-----------+----------------+
              |
  +-----------+-----------+----------------+
  |                       |                |
  v                       v                v
IsAdmin?               IsStaff?       IsOwnerOrStaff?
  |                       |                |
Yes --> Allow            Yes --> Allow   Owner or Staff/Admin?
No  --> Deny             No  --> Deny    Yes --> Allow
                                           No  --> Deny

```


```
User Login Request
      |
      v
[Validate Credentials]
      |
      v
[Generate JWT using SimpleJWT]
      |
      v
[Return Access + Refresh Tokens to Client]
      |
      v
Client uses Access Token in Authorization header
      |
      v
DRF JWTAuthentication validates -> sets request.user
      |
      v
Permissions (IsAuthenticated / IsOwnerOrStaff / IsAdmin) applied
      |
      v
Access granted or denied

```




## ⚙️ Rate Limiting & Throttling

To prevent abuse, **SmartBank** uses **DRF’s built-in throttling**.

| Endpoint Type | Throttle | Limit | Description |
|----------------|-----------|--------|--------------|
| **Login** | `LoginUserThrottle`, `LoginAnonThrottle` | `5/min` | Prevents brute-force login attacks |
| **Register** | `RegisterUserThrottle`, `RegisterAnonThrottle` | `3/min` | Avoids spam user registration |
| **Transactions** | `TransactionUserThrottle` | `10/min` | Prevents frequent balance operations |

```python
# settings.py
REST_FRAMEWORK = {
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.UserRateThrottle',
        'rest_framework.throttling.AnonRateThrottle',
    ],
    'DEFAULT_THROTTLE_RATES': {
        'login_user': '5/min',
        'login_anon': '5/min',
        'register_user': '3/min',
        'register_anon': '3/min',
        'transaction_user': '10/min',
    }
}
````

---

## 🧪 Testing

All endpoints are tested using **Django’s built-in test framework** and **DRF’s APIClient**.

### Example test – Register and login

```python
# authentication/tests/test_auth.py
from rest_framework.test import APITestCase
from rest_framework import status

class AuthTests(APITestCase):
    def test_user_registration_and_login(self):
        register_response = self.client.post('/api/auth/register/', {
            'username': 'john',
            'email': 'john@example.com',
            'password': 'secure123'
        })
        self.assertEqual(register_response.status_code, status.HTTP_201_CREATED)

        login_response = self.client.post('/api/auth/login/', {
            'email': 'john@example.com',
            'password': 'secure123'
        })
        self.assertEqual(login_response.status_code, status.HTTP_200_OK)
        self.assertIn('access', login_response.data)
```

### Run tests:

```bash
python manage.py test
```

---

## 🧰 Setup & Installation

### 1️⃣ Clone the repository

```bash
git clone https://github.com/venumadhav2407/HCL-hackthon2025.git
cd smartbank
```

### 2️⃣ Create virtual environment

```bash
python -m venv venv
source venv/bin/activate   # for Linux/macOS
venv\Scripts\activate      # for Windows
```

### 3️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Apply migrations

```bash
python manage.py migrate
```

### 5️⃣ Create superuser (for admin access)

```bash
python manage.py createsuperuser
```
username:admin
passwd: admin

### 6️⃣ Run development server

```bash
python manage.py runserver
```

---

## 🔐 Authentication Workflow

1. User registers → system hashes password (bcrypt)
2. User logs in → JWT access & refresh tokens are generated
3. Access token used for API calls (`Authorization: Bearer <token>`)
4. Refresh token used to renew access token
5. Role permissions applied dynamically per endpoint

---

## 📦 Example API Usage

### Register a user

```bash
POST /api/auth/register/
{
  "username": "alice",
  "email": "alice@example.com",
  "password": "secure123",
  "role": "USER",
}
```

### Login (get JWT)

```bash
POST /api/auth/login/
{
  "email": "alice@example.com",
  "password": "secure123"
}
```

**Response:**

```json
{
  "access": "eyJ0eXAiOiJKV1QiLCJh...",
  "refresh": "eyJ0eXAiOiJKV1QiLCJh..."
}
```

### Create account

```bash
POST /api/accounts/create/
Authorization: Bearer <access_token>
{
  "account_type": "SAVINGS",
  "balance": 2000
}
```

---

## 🧑‍💻 Role-Based Access Examples

| Role      | Allowed Actions                                       |
| --------- | ----------------------------------------------------- |
| **Admin** | View all accounts, manage users, deposits/withdrawals |
| **Staff** | View/manage customer accounts                         |
| **User**  | Create and manage their own account only              |

---

## 🧩 Future Enhancements

* 🧾 **Transaction History Logs**
* 💬 **Internal Staff Messaging**
* 📈 **Analytics Dashboard (React + Chart.js)**
* 💳 **Card Management Module**
* 🧠 **AI-based Fraud Detection**

---

## 🧑‍🏫 Demo Flow Summary

1. **Register** → Create user account
2. **Login** → Get JWT tokens
3. **Create Account** → Choose type & deposit
4. **Deposit/Withdraw** → Test business logic & throttling
5. **Profile View** → Verify role-based permissions

---

## 🧾 License

This project is released under the **MIT License**.
You’re free to use, modify, and distribute it — attribution appreciated.

---




