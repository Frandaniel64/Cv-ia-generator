# Authentication API Documentation

## Overview

The CVForge Authentication API provides secure user registration, login, and token management using JWT (JSON Web Tokens).

## Base URL

```
http://localhost:8000/api/v1/auth
```

## Authentication Flow

1. **Register** or **Login** to receive access and refresh tokens
2. Include the **access token** in the `Authorization` header for protected endpoints
3. Use the **refresh token** to get new access tokens when they expire

---

## Endpoints

### 1. Register New User

Create a new user account and receive authentication tokens.

**Endpoint:** `POST /register`

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "SecurePass123",
  "full_name": "John Doe"
}
```

**Password Requirements:**
- Minimum 8 characters
- At least 1 uppercase letter
- At least 1 lowercase letter
- At least 1 digit

**Response:** `201 Created`
```json
{
  "user": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "email": "user@example.com",
    "full_name": "John Doe",
    "subscription_tier": "free",
    "created_at": "2024-01-15T10:30:00Z"
  },
  "tokens": {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer",
    "expires_in": 1800
  }
}
```

**Errors:**
- `400 Bad Request` - Email already registered or validation failed
- `500 Internal Server Error` - Server error

---

### 2. Login

Authenticate with email and password.

**Endpoint:** `POST /login`

**Request Body:**
```json
{
  "email": "user@example.com",
  "password": "SecurePass123"
}
```

**Response:** `200 OK`
```json
{
  "user": {
    "id": "550e8400-e29b-41d4-a716-446655440000",
    "email": "user@example.com",
    "full_name": "John Doe",
    "subscription_tier": "free",
    "created_at": "2024-01-15T10:30:00Z"
  },
  "tokens": {
    "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
    "token_type": "bearer",
    "expires_in": 1800
  }
}
```

**Errors:**
- `401 Unauthorized` - Invalid credentials

---

### 3. Refresh Token

Get new access token using refresh token.

**Endpoint:** `POST /refresh`

**Request Body:**
```json
{
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "refresh_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "expires_in": 1800
}
```

**Errors:**
- `401 Unauthorized` - Invalid or expired refresh token

---

### 4. Get Current User

Get authenticated user's profile information.

**Endpoint:** `GET /me`

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:** `200 OK`
```json
{
  "id": "550e8400-e29b-41d4-a716-446655440000",
  "email": "user@example.com",
  "full_name": "John Doe",
  "subscription_tier": "free",
  "created_at": "2024-01-15T10:30:00Z"
}
```

**Errors:**
- `401 Unauthorized` - Invalid or missing token

---

### 5. Logout

Logout current user (client should discard tokens).

**Endpoint:** `POST /logout`

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:** `200 OK`
```json
{
  "message": "Successfully logged out"
}
```

**Note:** Since we use stateless JWT tokens, logout is handled client-side by discarding tokens.

---

### 6. Verify Token

Verify if access token is valid.

**Endpoint:** `GET /verify`

**Headers:**
```
Authorization: Bearer <access_token>
```

**Response:** `200 OK`
```json
{
  "message": "Token is valid"
}
```

**Errors:**
- `401 Unauthorized` - Invalid or expired token

---

## Token Management

### Access Token
- **Expiration:** 30 minutes (configurable)
- **Usage:** Include in `Authorization: Bearer <token>` header for all protected endpoints
- **Type:** JWT with user ID and email

### Refresh Token
- **Expiration:** 7 days (configurable)
- **Usage:** Use to obtain new access tokens
- **Type:** JWT with user ID and email

### Token Storage (Client-Side)
- Store tokens securely (e.g., httpOnly cookies or secure storage)
- Never expose tokens in URLs or logs
- Clear tokens on logout

---

## Error Responses

All errors follow this format:

```json
{
  "detail": "Error message description"
}
```

### Common HTTP Status Codes
- `200 OK` - Success
- `201 Created` - Resource created successfully
- `400 Bad Request` - Invalid request data
- `401 Unauthorized` - Authentication failed
- `403 Forbidden` - Insufficient permissions
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server error

---

## Testing with cURL

### Register
```bash
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "TestPass123",
    "full_name": "Test User"
  }'
```

### Login
```bash
curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "TestPass123"
  }'
```

### Get Current User
```bash
curl -X GET http://localhost:8000/api/v1/auth/me \
  -H "Authorization: Bearer <your_access_token>"
```

---

## Interactive API Documentation

FastAPI provides interactive API documentation:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

These interfaces allow you to test all endpoints directly from your browser.

---

## Security Best Practices

1. **Always use HTTPS in production**
2. **Store tokens securely** (httpOnly cookies recommended)
3. **Implement token refresh** before access token expires
4. **Clear tokens on logout**
5. **Never log or expose tokens**
6. **Use strong passwords** (enforced by validation)
7. **Implement rate limiting** (configured in settings)

---

## Configuration

Key settings in `.env`:

```env
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
REFRESH_TOKEN_EXPIRE_DAYS=7
```

**Important:** Change `SECRET_KEY` in production to a strong random value!
