# SkillSwap Project Documentation

## Overview
SkillSwap is a Learning Management System (LMS) designed to connect students with tutors for skill-sharing and learning opportunities.

## Project Goals
1. Create an accessible platform for skill-sharing
2. Enable tutors to create and manage courses
3. Provide students with a way to discover and enroll in courses
4. Facilitate communication between students and tutors
5. Enable feedback and rating system

## User Roles

### Student
- Browse available courses
- Enroll in courses
- Track progress
- Take notes
- Chat with tutors
- Leave reviews

### Tutor
- Create and manage courses
- Upload course content
- Manage enrolled students
- View and respond to student requests
- View ratings and reviews

### Admin
- Manage users
- Approve/reject tutor applications
- View system reports
- Monitor platform activity

## Key Modules

### Authentication & Authorization
- User registration and login
- Role-based access control
- JWT token management

### Course Management
- Course creation and editing
- Lesson management
- Progress tracking
- Enrollment management

### Communication
- Real-time messaging
- Conversation management

### Review System
- Rating and review submission
- Review display and management

## Database Schema

See [erd.png](erd.png) for the Entity Relationship Diagram.

## API Endpoints

See [api_documentation.md](api_documentation.md) for detailed API documentation.

## Development Guidelines

1. Follow RESTful API conventions
2. Use proper error handling and validation
3. Implement comprehensive testing
4. Document code thoroughly
5. Use environment variables for configuration
