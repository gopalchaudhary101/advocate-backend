# Advocate Management System — Backend API

Secure FastAPI backend for legal case management, built with MongoDB, JWT authentication, and role-based access control (RBAC). Handles the core operations a small legal practice needs: case tracking, client appointments, documents, billing, and secure client/lawyer communication.

## Features

- JWT-based authentication with role-based access control (admin / lawyer / client roles)
- Case management: create, update, track, and search legal cases
- Appointment scheduling between clients and lawyers
- Document upload and management tied to specific cases
- Secure messaging between clients and their assigned lawyer
- Notifications for case updates and appointments
- Payment tracking for billed services
- Analytics endpoints for case load and activity reporting
- Centralized exception handling with custom error types

## Tech Stack

- Framework: FastAPI (Python)
- Database: MongoDB
- Auth: JWT, role-based permissions
- Structure: layered architecture (API routes / core security / exceptions / dependencies)

## Project Structure

- app/api/v1/endpoints/ — auth, cases, appointments, documents, messages, notifications, payments, profile, users, admin, analytics
- app/core/ — jwt.py, permissions.py, security.py
- app/dependencies/ — auth.py (request-scoped auth dependencies)
- app/exceptions/ — custom API/auth/not-found exception classes and handlers
- app/config.py — app configuration
- app/database.py — MongoDB connection setup
- scripts/ — utility and setup scripts

## Getting Started

- Install dependencies: pip install -r requirements.txt
- Copy .env.example to .env and set your own MongoDB URI and secrets — never commit real credentials
- Run the API: uvicorn app.main:app --reload
- Interactive API docs are available at /docs (FastAPI's built-in Swagger UI) once running

## Security Notes

All case, document, and messaging endpoints require a valid JWT and are scoped by role — clients can only access their own cases, lawyers only their assigned caseload, and admin-only routes are separately protected.

## License

MIT
