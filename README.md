# 🌐 Lost & Found Platform

A production-ready, full-stack web application that helps communities report, discover, and recover lost items.  
Built using React, FastAPI, and MySQL with a focus on scalability, security, clean architecture, and an excellent user experience.

---

## 🚀 Overview

This platform connects people who have lost items with those who have found them.  
It includes secure authentication, advanced item filtering, a multi-step claim verification system, cloud image uploads, and an admin-controlled dashboard to manage everything.

Features include:
- Decoupled architecture  
- Cloud-hosted images  
- Email verification system  
- Robust claim verification workflow  
- Fully responsive UI  

---

## ⭐ Key Features

### 👥 User Features
- **Secure Authentication**
  - JWT login system  
  - Email verification on signup  
  - Password hashing  
  - Password reset via email  
- **Report Lost/Found Items**
  - Easy structured forms  
  - Upload multiple images  
  - Category, location, and date tagging  
- **Smart Search & Filters**
  - Search by title or description  
  - Filters for category, date, type, and status  
- **Claiming Workflow**
  - Submit proof with images  
  - Track claim status  
  - Notifications for approvals or rejections  
- **Personal Dashboard**
  - View reported items  
  - Track and manage submitted claims  
- **Modern UI/UX**
  - Smooth transitions  
  - Skeleton loaders  
  - Toast notifications  
  - Mobile-first responsiveness  

### 🔐 Admin Features
- Admin-only login  
- Review and approve/reject claims  
- Manage all items and categories  
- Resolve items and close cases  
- User management  
- System analytics and metrics  

### 🛡 Security Features
- JWT-based authentication  
- Role-Based Access Control (RBAC)  
- Rate limiting with SlowAPI  
- CORS protection  
- Password hashing with bcrypt  
- Strong input validation using Pydantic  

### ☁️ Cloud & Infrastructure
- Cloudinary integration for images  
- Alembic migrations  
- SMTP email service  
- Docker-ready backend  

---

## 🧰 Tech Stack

### **Frontend**
- React 18  
- Tailwind CSS  
- React Router  
- Axios  
- Context API  
- Lucide Icons  

### **Backend**
- FastAPI  
- SQLAlchemy ORM  
- MySQL  
- Pydantic  
- JWT Authentication  
- Uvicorn  

### **Infrastructure**
- Cloudinary  
- Alembic  
- SMTP Email  
- Docker (optional)  

---

## ⚙️ Getting Started

### ✔ Prerequisites
- Node.js 16+  
- Python 3.9+  
- MySQL Server  

---


### 1. Clone the Repository
```bash
git clone https://github.com/Priyesh-11/lost-n-found-local.git
cd lost-n-found
```

### 2. Backend Setup

Navigate to the backend directory:
```bash
cd backend
```

Create a virtual environment and activate it:
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate
```

Install dependencies:
```bash
pip install -r requirements.txt
```

Configure environment variables:
1. Copy `.env.example` to `.env`.
2. Update `.env` with your MySQL credentials, Cloudinary keys, and SMTP settings.

Run database migrations:
```bash
alembic upgrade head
```

Start the server:
```bash
uvicorn app.main:app --reload
```
The API will be available at `http://localhost:8000`.

### 3. Frontend Setup

Navigate to the frontend directory:
```bash
cd ../frontend
```

Install dependencies:
```bash
npm install
```

Configure environment variables:
1. Copy `.env.example` to `.env`.
2. Ensure `REACT_APP_API_URL` points to your backend (default: `http://localhost:8000/api/v1`).

Start the development server:
```bash
npm start
```
The application will be available at `http://localhost:3000`.

## Project Structure

```
lost-n-found/
├── backend/
│   ├── app/
│   │   ├── api/          # API route handlers
│   │   ├── core/         # Config and security
│   │   ├── crud/         # Database operations
│   │   ├── models/       # SQLAlchemy models
│   │   ├── schemas/      # Pydantic schemas
│   │   └── main.py       # Application entry point
│   ├── alembic/          # Migration scripts
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── components/   # Reusable UI components
│   │   ├── contexts/     # React Context (Auth, etc.)
│   │   ├── pages/        # Application pages
│   │   └── services/     # API service calls
│   └── package.json
│
└── README.md
```

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

