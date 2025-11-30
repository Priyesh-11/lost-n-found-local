# Lost & Found Platform

A modern, full-stack web application designed to help communities report and recover lost items. Built with a focus on user experience, security, and scalability.

## Overview

This platform connects people who have lost items with those who have found them. It features a secure authentication system, real-time reporting, an intuitive dashboard, and an admin panel for managing claims. The application is built using a decoupled architecture with a React frontend and a FastAPI backend.

## Features

- **User Authentication**: Secure sign-up/login with email verification and password recovery.
- **Item Reporting**: Easy-to-use forms for reporting lost and found items with image uploads.
- **Smart Matching**: Browse and search for items with advanced filters.
- **Claims System**: Secure claim process with status tracking (Pending, Approved, Rejected).
- **Admin Dashboard**: Comprehensive tools for administrators to manage users, items, and claims.
- **Responsive Design**: Fully optimized for mobile, tablet, and desktop devices.

## Tech Stack

### Frontend
- **React 18**: Component-based UI library.
- **Tailwind CSS**: Utility-first CSS framework for styling.
- **React Router**: Client-side routing.
- **Axios**: HTTP client for API requests.
- **Lucide React**: Beautiful, consistent icons.

### Backend
- **FastAPI**: High-performance Python web framework.
- **MySQL**: Relational database for structured data storage.
- **SQLAlchemy**: ORM for database interactions.
- **Pydantic**: Data validation and settings management.
- **JWT**: Secure JSON Web Token authentication.

### Infrastructure & Tools
- **Cloudinary**: Cloud storage for item images.
- **Alembic**: Database migration tool.
- **Docker** (Optional): Containerization support.

## Getting Started

Follow these steps to set up the project locally.

### Prerequisites
- Node.js (v16+)
- Python (v3.9+)
- MySQL Server

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/lost-n-found.git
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

## License

This project is licensed under the MIT License.
