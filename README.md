# Flask API with JWT Authentication and MongoDB

A clean and well-structured Flask API project with JWT authentication and MongoDB as the database.

## Features

- 🔐 JWT-based authentication
- 🗄️ MongoDB integration with PyMongo
- 🔒 Password hashing with bcrypt
- 🛡️ Protected routes with token verification
- 📝 User registration and login
- 👤 User profile management
- 🚀 Clean project structure

## Project Structure

```
agentwork/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── env.example           # Environment variables template
├── README.md             # This file
├── models/               # Database models
│   ├── __init__.py
│   ├── database.py       # MongoDB connection
│   └── user.py          # User model
└── routes/               # API routes
    ├── __init__.py
    └── auth_routes.py    # Authentication endpoints
```

## Setup Instructions

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up MongoDB

Make sure you have MongoDB installed and running locally, or use a cloud MongoDB service like MongoDB Atlas.

### 3. Environment Configuration

Copy the example environment file and configure your settings:

```bash
cp env.example .env
```

Edit the `.env` file with your configuration:

```env
SECRET_KEY=your-secret-key-change-this-in-production
JWT_SECRET_KEY=your-jwt-secret-key-change-this-in-production
MONGODB_URI=mongodb://localhost:27017/flask_auth_db
```

### 4. Run the Application

```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Authentication Endpoints

#### Register User
- **URL**: `POST /api/auth/register`
- **Description**: Register a new user
- **Request Body**:
  ```json
  {
    "email": "user@example.com",
    "password": "password123",
    "name": "John Doe"
  }
  ```
- **Response**:
  ```json
  {
    "message": "User registered successfully",
    "token": "jwt_token_here",
    "user": {
      "id": "user_id",
      "email": "user@example.com",
      "name": "John Doe"
    }
  }
  ```

#### Login User
- **URL**: `POST /api/auth/login`
- **Description**: Login with email and password
- **Request Body**:
  ```json
  {
    "email": "user@example.com",
    "password": "password123"
  }
  ```
- **Response**:
  ```json
  {
    "message": "Login successful",
    "token": "jwt_token_here",
    "user": {
      "id": "user_id",
      "email": "user@example.com",
      "name": "John Doe"
    }
  }
  ```

#### Get User Profile
- **URL**: `GET /api/auth/user`
- **Description**: Get current user information (requires authentication)
- **Headers**: `Authorization: Bearer <jwt_token>`
- **Response**:
  ```json
  {
    "user": {
      "id": "user_id",
      "email": "user@example.com",
      "name": "John Doe"
    }
  }
  ```

#### Verify Token
- **URL**: `POST /api/auth/verify`
- **Description**: Verify JWT token validity
- **Request Body**:
  ```json
  {
    "token": "jwt_token_here"
  }
  ```
- **Response**:
  ```json
  {
    "valid": true,
    "user": {
      "id": "user_id",
      "email": "user@example.com",
      "name": "John Doe"
    }
  }
  ```

### General Endpoints

#### Health Check
- **URL**: `GET /health`
- **Description**: Check if the API is running
- **Response**:
  ```json
  {
    "status": "healthy",
    "message": "API is running"
  }
  ```

#### Home
- **URL**: `GET /`
- **Description**: Welcome message
- **Response**:
  ```json
  {
    "message": "Flask API with JWT Authentication and MongoDB"
  }
  ```

## Authentication

The API uses JWT (JSON Web Tokens) for authentication. To access protected endpoints:

1. Register or login to get a JWT token
2. Include the token in the `Authorization` header:
   ```
   Authorization: Bearer <your_jwt_token>
   ```

## Error Handling

The API returns appropriate HTTP status codes and error messages:

- `200` - Success
- `201` - Created (for registration)
- `400` - Bad Request (validation errors)
- `401` - Unauthorized (invalid/missing token)
- `500` - Internal Server Error

## Security Features

- Passwords are hashed using bcrypt
- JWT tokens expire after 24 hours
- Input validation for email and password
- CORS enabled for cross-origin requests
- Secure token verification

## Development

### Running in Development Mode

The application runs in debug mode by default when you run `python app.py`.

### Testing the API

You can test the API using tools like:
- Postman
- curl
- Insomnia
- Any HTTP client

Example curl commands:

```bash
# Register a user
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "password123", "name": "Test User"}'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "test@example.com", "password": "password123"}'

# Get user profile (replace TOKEN with actual token)
curl -X GET http://localhost:5000/api/auth/user \
  -H "Authorization: Bearer TOKEN"
```

## Production Deployment

For production deployment:

1. Change all secret keys in the `.env` file
2. Use a proper MongoDB URI with authentication
3. Set up proper logging
4. Use a production WSGI server like Gunicorn
5. Set up HTTPS
6. Configure proper CORS settings

## License

This project is open source and available under the MIT License.

