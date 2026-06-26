# SkillSwap - Learning Management System

A comprehensive learning management system (LMS) that connects students with tutors for skill-sharing and learning.

## Features

- **Student Features**: Enroll in courses, take notes, track progress, chat with tutors, leave reviews
- **Tutor Features**: Create and manage courses, upload content, manage students, view reviews
- **Admin Features**: Manage users, approve tutor applications, view system reports
- **Chat System**: Real-time messaging between students and tutors
- **Review System**: Students can rate and review tutors
- **Progress Tracking**: Monitor course completion and student progress

## Tech Stack

### Frontend
- React 18+ with Vite
- React Router for navigation
- Context API for state management
- Axios for API calls

### Backend
- Flask (Python)
- SQLAlchemy ORM
- JWT for authentication
- PostgreSQL (recommended) or SQLite

## Project Structure

```
skillswap/
├── client/           # React Frontend
├── server/           # Flask Backend
└── docs/             # Documentation
```

## Getting Started

### Prerequisites
- Node.js (v16+)
- Python (v3.8+)
- PostgreSQL (optional, SQLite included)

### Frontend Setup

```bash
cd client
npm install
npm run dev
```

### Backend Setup

```bash
cd server
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
python run.py
```

## API Documentation

See [docs/api_documentation.md](docs/api_documentation.md) for detailed API endpoints.

## Contributing

Contributions are welcome! Please follow the project structure and coding standards.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
