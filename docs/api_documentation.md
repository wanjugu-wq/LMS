# SkillSwap API Documentation

## Base URL
```
http://localhost:5000/api
```

## Authentication
All protected endpoints require a JWT token in the `Authorization` header:
```
Authorization: Bearer <token>
```

## Endpoints

### Authentication

#### POST /auth/login
Login user and get JWT token
- **Body**: `{ email, password }`
- **Response**: `{ token, user }`

#### POST /auth/register
Register new user
- **Body**: `{ username, email, password, confirmPassword }`
- **Response**: `{ message, user }`

#### POST /auth/logout
Logout user
- **Response**: `{ message }`

### Courses

#### GET /courses
Get all courses
- **Response**: `{ courses: [] }`

#### GET /courses/:id
Get course by ID
- **Response**: `{ course }`

#### POST /courses
Create new course (Tutor only)
- **Body**: `{ title, description, category }`
- **Response**: `{ course }`

#### PUT /courses/:id
Update course (Tutor only)
- **Body**: `{ title, description, category }`
- **Response**: `{ course }`

### Users

#### GET /users/profile
Get current user profile
- **Response**: `{ user }`

#### PUT /users/profile
Update user profile
- **Body**: `{ username, bio, avatar }`
- **Response**: `{ user }`

### Enrollments

#### GET /enrollments
Get user enrollments
- **Response**: `{ enrollments: [] }`

#### POST /enrollments
Enroll in a course
- **Body**: `{ courseId }`
- **Response**: `{ enrollment }`

### Reviews

#### GET /reviews/tutor/:tutorId
Get reviews for a tutor
- **Response**: `{ reviews: [] }`

#### POST /reviews
Create a review
- **Body**: `{ tutorId, rating, comment }`
- **Response**: `{ review }`

### Messages

#### GET /messages/:conversationId
Get messages in a conversation
- **Response**: `{ messages: [] }`

#### POST /messages
Send a message
- **Body**: `{ receiverId, content }`
- **Response**: `{ message }`

## Error Handling

All error responses follow this format:
```json
{
  "error": "Error message",
  "status": 400
}
```

## Status Codes
- 200: Success
- 201: Created
- 400: Bad Request
- 401: Unauthorized
- 403: Forbidden
- 404: Not Found
- 500: Internal Server Error
